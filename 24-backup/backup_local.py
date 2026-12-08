"""Local-only rolling ZIP backups. Python 3.9+. No Git or network writes."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import tempfile
import zipfile
from contextlib import contextmanager

MAX_BYTES = 512 * 1024 * 1024
MAX_FILES = 20000
KINDS = {'application', 'game', 'tool', 'prototype', 'script', 'document'}
SKIP = {'.git', 'node_modules', 'library', 'temp', 'obj', 'bin', 'dist', 'build', '__pycache__', 'credentials', 'secrets', 'logs', '.venv', 'private'}
MANIFEST = '_backup_manifest.json'


def safe_path(name):
    if not isinstance(name, str) or not name or len(name) > 1024 or re.search(r'[\x00-\x1f\\:*?"<>|%]', name) or name.startswith('/'):
        return False
    return all(p not in ('', '.', '..') and not p.endswith(('.', ' ')) and not re.match(r'^(con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)', p, re.I) for p in name.split('/'))


def excluded(name):
    p = PurePosixPath(name)
    return any(x.lower() in SKIP or x.lower().startswith('.env') for x in p.parts) or p.suffix.lower() in {'.pem', '.key', '.pfx', '.p12', '.kdbx'}


def scan(source):
    entries = []
    skipped = 0
    total = 0
    seen = set()
    for base, dirs, names in os.walk(source, followlinks=False):
        base = Path(base)
        for d in list(dirs):
            p = base / d
            if p.is_symlink() or excluded(p.relative_to(source).as_posix()):
                dirs.remove(d)
                skipped += 1
        for name in sorted(names):
            p = base / name
            rel = p.relative_to(source).as_posix()
            st = p.lstat()
            if not stat.S_ISREG(st.st_mode) or excluded(rel):
                skipped += 1
                continue
            if not safe_path(rel) or rel.casefold() == MANIFEST.casefold() or rel.casefold() in seen:
                raise ValueError('Unsafe or conflicting source path')
            seen.add(rel.casefold())
            total += st.st_size
            if total > MAX_BYTES or len(entries) >= MAX_FILES:
                raise ValueError('Backup size/file limit exceeded')
            entries.append((rel, p, st.st_size))
    return sorted(entries), skipped


def verify(archive, destination=None):
    with zipfile.ZipFile(archive) as z:
        infos = z.infolist()
        names = [i.filename for i in infos]
        if len(infos) > MAX_FILES + 1 or len({n.casefold() for n in names}) != len(names) or any(not safe_path(n) or i.is_dir() or stat.S_ISLNK(i.external_attr >> 16) for n, i in zip(names, infos)):
            raise ValueError('Unsafe archive entries')
        if sum(i.file_size for i in infos) > MAX_BYTES + 8 * 1024 * 1024:
            raise ValueError('Archive exceeds limit')
        manifest = json.loads(z.read(MANIFEST))
        if manifest.get('format') != 1 or not isinstance(manifest.get('files'), list):
            raise ValueError('Invalid manifest')
        rows = manifest['files']
        expected = {r['path']: r for r in rows}
        if len(rows) != len(expected) or set(expected) != set(names) - {MANIFEST}:
            raise ValueError('Manifest mismatch')
        total = 0
        for name, row in expected.items():
            info = z.getinfo(name)
            total += info.file_size
            if total > MAX_BYTES or excluded(name) or row['size'] != info.file_size:
                raise ValueError('Invalid entry size or scope')
            data = z.read(name)
            if hashlib.sha256(data).hexdigest() != row['sha256']:
                raise ValueError('Checksum mismatch')
            if destination is not None:
                target = destination / name
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open('xb') as f:
                    f.write(data)
        return {'files': len(rows), 'bytes': total, 'verified': True}


@contextmanager
def lock(folder):
    guard = folder / '.backup-lock'
    guard.mkdir()
    try:
        yield
    finally:
        guard.rmdir()


def backup(source, root, kind, project):
    source, root = source.resolve(), root.resolve()
    if not source.is_dir() or source == root or source in root.parents or root in source.parents:
        raise ValueError('Source and backup root must be separate directories')
    if kind not in KINDS or not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,63}', project) or not safe_path(project):
        raise ValueError('Invalid project identity')
    folder = root / kind / project
    if any(p.is_symlink() for p in (root / kind, folder)):
        raise ValueError('Symlink backup directory')
    folder.mkdir(parents=True, exist_ok=True)
    with lock(folder):
        entries, skipped = scan(source)
        if not entries:
            raise ValueError('No eligible files')
        fd, temp = tempfile.mkstemp(prefix='.candidate-', suffix='.zip', dir=folder)
        os.close(fd)
        candidate = Path(temp)
        try:
            manifest = {'format': 1, 'kind': kind, 'project': project, 'files': []}
            with zipfile.ZipFile(candidate, 'w', zipfile.ZIP_DEFLATED) as z:
                for rel, p, size in entries:
                    if p.is_symlink() or not p.is_file() or p.stat().st_size != size:
                        raise ValueError('Source changed during backup')
                    data = p.read_bytes()
                    if len(data) != size:
                        raise ValueError('Source changed during read')
                    z.writestr(rel, data)
                    manifest['files'].append({'path': rel, 'size': size, 'sha256': hashlib.sha256(data).hexdigest()})
                z.writestr(MANIFEST, json.dumps(manifest, sort_keys=True))
            report = verify(candidate)
            with candidate.open('rb') as f:
                os.fsync(f.fileno())
            os.replace(candidate, folder / 'latest.zip')
            return {**report, 'skipped': skipped, 'archive': str(folder / 'latest.zip'), 'scope': 'local-only'}
        finally:
            candidate.unlink(missing_ok=True)


def restore(archive, destination):
    destination = destination.absolute()
    if destination.exists() or destination.is_symlink() or not destination.parent.is_dir():
        raise ValueError('Restore requires a new folder in an existing parent')
    # Reserve the destination exclusively. On failure, leave partial files for inspection.
    destination.mkdir()
    return verify(archive, destination)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest='action', required=True)
    b = s.add_parser('backup')
    b.add_argument('source', type=Path)
    b.add_argument('kind', choices=sorted(KINDS))
    b.add_argument('project')
    b.add_argument('--root', type=Path, default=Path(__file__).resolve().parent / 'local')
    v = s.add_parser('verify'); v.add_argument('archive', type=Path)
    r = s.add_parser('restore'); r.add_argument('archive', type=Path); r.add_argument('destination', type=Path)
    a = p.parse_args()
    try:
        result = backup(a.source, a.root, a.kind, a.project) if a.action == 'backup' else verify(a.archive) if a.action == 'verify' else restore(a.archive, a.destination)
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as e:
        p.exit(1, 'Backup operation blocked: ' + type(e).__name__ + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

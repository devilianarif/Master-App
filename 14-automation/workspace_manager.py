"""Local workspace planning, read-only inspection and explicit single-repo clone."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SAFE_NAME = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,127}')
REMOTE = re.compile(r'https://github\.com/([A-Za-z0-9][A-Za-z0-9-]{0,38})/([A-Za-z0-9_.-]{1,128})\.git')


def git(path, *args, timeout=30):
    env = {**os.environ, 'GIT_OPTIONAL_LOCKS': '0', 'GIT_TERMINAL_PROMPT': '0'}
    return subprocess.run(['git', '-C', str(path), *args], capture_output=True,
                          text=True, timeout=timeout, env=env)


def safe_segment(value):
    return (isinstance(value, str) and SAFE_NAME.fullmatch(value) is not None
            and not value.endswith('.') and not re.match(r'^(con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)', value, re.I))


def validate_registry(raw):
    if not isinstance(raw, dict) or not isinstance(raw.get('repositories'), list) or len(raw['repositories']) > 10000:
        raise ValueError('Invalid registry')
    seen_names, seen_paths, seen_remotes = set(), set(), set()
    result = []
    for row in raw['repositories']:
        if not isinstance(row, dict):
            raise ValueError('Invalid repository row')
        name, local, remote, branch = (row.get(k) for k in ('name', 'localPath', 'remote', 'observedDefaultBranch'))
        if not safe_segment(name) or not safe_segment(local) or not isinstance(remote, str) or not REMOTE.fullmatch(remote):
            raise ValueError('Invalid repository identity/path/remote')
        if not isinstance(branch, str) or not branch or len(branch) > 200 or branch.startswith('-') or any(ord(c) < 32 for c in branch):
            raise ValueError('Invalid observed branch')
        if name.casefold() in seen_names or local.casefold() in seen_paths or remote.casefold() in seen_remotes:
            raise ValueError('Duplicate repository identity/path/remote')
        seen_names.add(name.casefold()); seen_paths.add(local.casefold()); seen_remotes.add(remote.casefold())
        result.append(dict(name=name, localPath=local, remote=remote, observedDefaultBranch=branch))
    return result


def inspect(workspace, row):
    path = workspace / row['localPath']
    record = {'name': row['name'], 'localPath': row['localPath'], 'observedDefaultBranch': row['observedDefaultBranch']}
    if path.is_symlink() or path.resolve().parent != workspace:
        return {**record, 'state': 'BLOCKED_PATH'}
    if not path.exists():
        return {**record, 'state': 'MISSING'}
    if not path.is_dir():
        return {**record, 'state': 'OCCUPIED'}
    top = git(path, 'rev-parse', '--show-toplevel')
    if top.returncode or Path(top.stdout.strip()).resolve() != path:
        return {**record, 'state': 'OCCUPIED'}
    origin = git(path, 'config', '--get', 'remote.origin.url')
    branch = git(path, 'symbolic-ref', '--short', 'HEAD')
    head = git(path, 'rev-parse', '--verify', 'HEAD')
    status = git(path, 'status', '--porcelain', '--untracked-files=normal')
    matches = origin.returncode == 0 and origin.stdout.strip().lower() == row['remote'].lower()
    clean = None if status.returncode else not bool(status.stdout.strip())
    current = None if branch.returncode else branch.stdout.strip()
    ready = matches and clean is True and current == row['observedDefaultBranch'] and head.returncode == 0
    return {**record, 'state': 'LOCAL_CHECKED' if ready else 'REVIEW', 'originMatches': matches,
            'branch': current, 'commit': None if head.returncode else head.stdout.strip(), 'clean': clean}


def plan(workspace, rows):
    workspace = workspace.resolve(strict=True)
    if not workspace.is_dir():
        raise ValueError('Workspace must be an existing directory')
    items = [inspect(workspace, row) for row in rows]
    return {'scope': 'local-only', 'remoteFreshness': 'NOT_CHECKED', 'freeBytes': shutil.disk_usage(workspace).free, 'repositories': items}


def clone_one(workspace, row, execute=False):
    workspace = workspace.resolve(strict=True)
    if not workspace.is_dir():
        raise ValueError('Workspace must be an existing directory')
    record = inspect(workspace, row)
    if record['state'] != 'MISSING':
        return {**record, 'clone': 'BLOCKED_EXISTING_PATH'}
    if not execute:
        return {**record, 'clone': 'PLAN_ONLY', 'requires': 'review disk size and remote access; explicit --execute'}
    path = workspace / row['localPath']
    path.mkdir()  # exclusive reservation; never delete on failure
    # Clone only the observed branch, without recursive submodules. No pull or push.
    args = ['-c', 'protocol.file.allow=never', '-c', 'protocol.ext.allow=never', 'clone', '--single-branch', '--no-recurse-submodules', '--branch', row['observedDefaultBranch'], '--', row['remote'], str(path)]
    result = git(workspace, *args, timeout=3600)
    if result.returncode:
        return {**record, 'clone': 'FAILED', 'recovery': 'Inspect reserved folder; no automatic deletion or retry'}
    checked = inspect(workspace, row)
    return {**checked, 'clone': 'CLONED' if checked['state'] == 'LOCAL_CHECKED' else 'REVIEW'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workspace', type=Path, required=True)
    p.add_argument('--registry', type=Path, default=ROOT / '01-registry/repositories.json')
    p.add_argument('--clone', metavar='NAME')
    p.add_argument('--execute', action='store_true')
    a = p.parse_args()
    try:
        if a.execute and not a.clone:
            raise ValueError('--execute requires --clone')
        if a.registry.stat().st_size > 8 * 1024 * 1024:
            raise ValueError('Registry exceeds size limit')
        rows = validate_registry(json.loads(a.registry.read_text(encoding='utf-8')))
        if a.clone:
            matches = [row for row in rows if row['name'] == a.clone]
            if len(matches) != 1:
                raise ValueError('Unknown repository')
            result = clone_one(a.workspace, matches[0], a.execute)
        else:
            result = plan(a.workspace, rows)
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        p.exit(1, 'Workspace operation blocked: ' + type(e).__name__ + '\n')
    print(json.dumps(result, indent=2))
    if a.clone and result['clone'] not in ('CLONED', 'PLAN_ONLY'):
        raise SystemExit(1)


if __name__ == '__main__':
    main()

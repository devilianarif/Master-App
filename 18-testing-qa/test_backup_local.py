import importlib.util
from pathlib import Path
import tempfile
import unittest
import zipfile

spec = importlib.util.spec_from_file_location('backup_local', Path(__file__).resolve().parents[1] / '24-backup' / 'backup_local.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class BackupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.src = self.base / 'src'; self.src.mkdir()
        self.root = self.base / 'backups'
        (self.src / 'main.cs').write_text('first')

    def save(self):
        return Path(m.backup(self.src, self.root, 'game', 'demo')['archive'])

    def test_roundtrip(self):
        archive = self.save()
        self.assertTrue(m.verify(archive)['verified'])
        m.restore(archive, self.base / 'restored')
        self.assertEqual((self.base / 'restored/main.cs').read_text(), 'first')

    def test_rolling(self):
        a = self.save(); (self.src / 'main.cs').write_text('second')
        self.assertEqual(a, self.save())
        self.assertEqual(len(list(a.parent.glob('*.zip'))), 1)
        m.restore(a, self.base / 'restored')
        self.assertEqual((self.base / 'restored/main.cs').read_text(), 'second')

    def test_excluded(self):
        (self.src / '.env.local').write_text('secret')
        (self.src / 'node_modules').mkdir(); (self.src / 'node_modules/a.js').write_text('a')
        self.assertEqual(m.verify(self.save())['files'], 1)

    def test_no_overwrite_restore(self):
        with self.assertRaises(ValueError): m.restore(self.save(), self.src)
        self.assertEqual((self.src / 'main.cs').read_text(), 'first')

    def test_bad_id(self):
        with self.assertRaises(ValueError): m.backup(self.src, self.root, 'game', '../x')

    def test_overlap(self):
        with self.assertRaises(ValueError): m.backup(self.src, self.src / 'backup', 'game', 'demo')

    def test_failure_preserves_previous(self):
        a = self.save(); before = a.read_bytes()
        (self.src / '_backup_manifest.json').write_text('collision')
        with self.assertRaises(ValueError): self.save()
        self.assertEqual(a.read_bytes(), before)

    def test_zip_traversal(self):
        a = self.base / 'bad.zip'
        with zipfile.ZipFile(a, 'w') as z: z.writestr('../escape', 'bad')
        with self.assertRaises(ValueError): m.verify(a)

    def test_lock(self):
        a = self.save(); (a.parent / '.backup-lock').mkdir()
        with self.assertRaises(FileExistsError): self.save()
        self.assertTrue(m.verify(a)['verified'])


if __name__ == '__main__': unittest.main()

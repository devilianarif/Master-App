import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('wm', Path(__file__).resolve().parents[1] / '14-automation/workspace_manager.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ROW = dict(name='demo', localPath='demo', remote='https://github.com/example/demo.git', observedDefaultBranch='main')


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()

    def test_registry(self):
        self.assertEqual(m.validate_registry({'repositories': [ROW]}), [ROW])

    def test_invalid_path(self):
        for path in ['../escape', '/root', 'C:abc', 'NUL', 'x.']:
            with self.assertRaises(ValueError): m.validate_registry({'repositories': [{**ROW, 'localPath': path}]})

    def test_invalid_remote(self):
        for remote in ['file:///tmp/repo', 'https://token@github.com/example/demo.git', 'https://elsewhere.com/example/demo.git']:
            with self.assertRaises(ValueError): m.validate_registry({'repositories': [{**ROW, 'remote': remote}]})

    def test_duplicate(self):
        with self.assertRaises(ValueError): m.validate_registry({'repositories': [ROW, {**ROW, 'name': 'DEMO'}]})

    def test_plan_no_write(self):
        self.assertEqual(m.plan(self.root, [ROW])['repositories'][0]['state'], 'MISSING')
        self.assertEqual(m.clone_one(self.root, ROW)['clone'], 'PLAN_ONLY')
        self.assertFalse((self.root / 'demo').exists())

    def test_occupied(self):
        (self.root / 'demo').mkdir(); (self.root / 'demo/file').write_text('keep')
        self.assertEqual(m.clone_one(self.root, ROW, True)['clone'], 'BLOCKED_EXISTING_PATH')
        self.assertEqual((self.root / 'demo/file').read_text(), 'keep')

    def test_real_git(self):
        path = self.root / 'demo'; path.mkdir()
        def run(*args): subprocess.run(['git', '-C', str(path), *args], check=True, capture_output=True)
        run('init', '-b', 'main'); run('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '--allow-empty', '-m', 'test')
        run('remote', 'add', 'origin', ROW['remote'])
        self.assertEqual(m.inspect(self.root, ROW)['state'], 'LOCAL_CHECKED')
        (path / 'draft').write_text('draft')
        self.assertEqual(m.inspect(self.root, ROW)['state'], 'REVIEW')
        run('remote', 'set-url', 'origin', 'https://github.com/example/other.git')
        self.assertFalse(m.inspect(self.root, ROW)['originMatches'])

    def test_failed_clone_preserves_folder(self):
        with patch.object(m, 'git', return_value=subprocess.CompletedProcess([], 1, '', 'failed')) as g:
            self.assertEqual(m.clone_one(self.root, ROW, True)['clone'], 'FAILED')
            self.assertTrue((self.root / 'demo').is_dir())
            self.assertIn('--no-recurse-submodules', g.call_args.args)
            self.assertIn('--single-branch', g.call_args.args)

    def test_symlink(self):
        try: (self.root / 'demo').symlink_to(self.root / 'elsewhere', target_is_directory=True)
        except OSError: self.skipTest('Symlink unavailable')
        self.assertEqual(m.inspect(self.root, ROW)['state'], 'BLOCKED_PATH')


if __name__ == '__main__': unittest.main()

import importlib.util, pathlib, tempfile, unittest, json, subprocess, shutil
root=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('audit',root/'14-automation/audit_workspace.py');audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
class Tests(unittest.TestCase):
    def test_registry(self):
        rows=json.loads((root/'01-registry/repositories.example.json').read_text())['repositories']
        self.assertEqual(len(rows),len({r['name'] for r in rows}))
        self.assertTrue(rows)
    def test_remote(self):
        self.assertEqual(audit.normalize_remote('git@github.com:abc/xyz.git'),'https://github.com/abc/xyz')
        self.assertIsNone(audit.normalize_remote('https://secret@github.com/abc/xyz.git'))
    def test_missing(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(audit.inspect(pathlib.Path(d),{'name':'x','localPath':'x'})['state'],'MISSING')
    def test_escape(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(audit.inspect(pathlib.Path(d),{'name':'x','localPath':'../x'})['state'],'PATH_OUTSIDE_WORKSPACE')
    @unittest.skipUnless(shutil.which('git'),'Git unavailable')
    def test_real_local_git(self):
        with tempfile.TemporaryDirectory() as d:
            base=pathlib.Path(d); path=base/'x';path.mkdir()
            def run(*args): subprocess.run(['git','-C',str(path),*args],check=True,capture_output=True)
            run('init','-b','main');run('-c','user.name=Test','-c','user.email=test@example.invalid','commit','--allow-empty','-m','test');run('remote','add','origin','https://github.com/abc/x.git')
            r={'name':'x','localPath':'x','remote':'https://github.com/abc/x.git','observedDefaultBranch':'main'}
            self.assertEqual(audit.inspect(base,r)['state'],'LOCAL_CHECKED')
            (path/'draft.txt').write_text('draft');self.assertEqual(audit.inspect(base,r)['state'],'REVIEW')
if __name__=='__main__': unittest.main()

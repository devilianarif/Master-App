"""R03/R04 read-only source inventory. Python 3.9+. Never reads source contents."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import tempfile
import unittest

LANG = dict(html="HTML", htm="HTML", css="CSS", scss="SCSS", js="JavaScript", mjs="JavaScript", cjs="JavaScript", ts="TypeScript", tsx="TSX", jsx="JSX", cs="C#", c="C", cpp="C++", h="C/C++ header", hpp="C++ header", java="Java", py="Python", php="PHP", sql="SQL", sh="Bash", ps1="PowerShell", bat="Batch", cmd="Batch", kt="Kotlin", swift="Swift", dart="Dart", lua="Lua", gd="GDScript", rs="Rust", go="Go", shader="ShaderLab", hlsl="HLSL", glsl="GLSL", json="JSON", yaml="YAML", yml="YAML", xml="XML", toml="TOML")
SKIP = {"node_modules", "library", "temp", "obj", "bin", "dist", "build", "logs", ".git", "backup", "backups", "versions", "vendor"}
MARKERS = {"package.json", "projectversion.txt", "project.godot", "manifest.json", "vite.config.ts", "vite.config.js", "cargo.toml", "go.mod", "pyproject.toml", "requirements.txt", "composer.json", "pubspec.yaml"}

def classify(paths):
    counts = Counter()
    markers = Counter()
    ignored = 0
    for name in paths:
        p = PurePosixPath(name)
        if any(part.lower() in SKIP for part in p.parts[:-1]):
            ignored += 1
            continue
        ext = p.suffix.lower().lstrip(".")
        if ext in LANG:
            counts[LANG[ext]] += 1
        if p.name.lower() in MARKERS or ext in {"csproj","sln","uproject"}:
            markers[p.name.lower()] += 1
    return {"trackedEntries":len(paths),"excludedEntries":ignored,"languageCounts":dict(sorted(counts.items())),"manifestNames":dict(sorted(markers.items()))}

def git(path,*args):
    env = {**os.environ,"GIT_OPTIONAL_LOCKS":"0","GIT_TERMINAL_PROMPT":"0"}
    p = subprocess.run(["git","-C",str(path),*args],stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60,env=env,check=True)
    return p.stdout

def inspect(path):
    path = path.resolve()
    top = Path(os.fsdecode(git(path,"rev-parse","--show-toplevel")).rstrip("\r\n")).resolve()
    if top != path:
        raise ValueError("Expected repository root")
    raw = git(path,"ls-files","-z")
    paths = list(dict.fromkeys(os.fsdecode(x) for x in raw.split(b"\0") if x))
    return {"scope":"local tracked index only","sourceContentsRead":False,"remoteFreshness":"NOT_CHECKED",**classify(paths)}

class Tests(unittest.TestCase):
    def test_languages(self):
        x=classify(["Assets/A.cs","src/a.tsx","tools/a.ps1","web/a.css"])
        self.assertEqual(x["languageCounts"],{"C#":1,"CSS":1,"PowerShell":1,"TSX":1})
    def test_nested_unity(self):
        x=classify(["Game One/ProjectSettings/ProjectVersion.txt","Game Two/ProjectSettings/ProjectVersion.txt"])
        self.assertEqual(x["manifestNames"]["projectversion.txt"],2)
    def test_skip(self):
        x=classify(["Game/Library/a.cs","node_modules/a.js","src/a.js","versions/old.js"])
        self.assertEqual(x["excludedEntries"],3)
        self.assertEqual(x["languageCounts"],{"JavaScript":1})
    def test_no_private_paths(self):
        x=classify(["private-customer-name/secret.js"])
        self.assertNotIn("private-customer-name",json.dumps(x))
    def test_git(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)
            git(path,"init")
            (path/"a.cs").write_text("example")
            git(path,"add","a.cs")
            (path/"untracked.js").write_text("example")
            self.assertEqual(inspect(path)["languageCounts"],{"C#":1})
            (path/"child").mkdir()
            with self.assertRaises(ValueError):
                inspect(path/"child")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo",type=Path)
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    if args.self_test:
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests))
        raise SystemExit(0 if result.wasSuccessful() else 1)
    if not args.repo or not args.repo.is_dir():
        parser.error("--repo must identify an existing local repository root")
    try:
        report=inspect(args.repo)
    except (OSError,ValueError,subprocess.SubprocessError):
        parser.exit(1,"Inventory blocked: repository root or Git operation invalid\n")
    print(json.dumps(report,indent=2,ensure_ascii=True))

if __name__=="__main__":
    main()

"""Read-only local Git inventory. No network or checkout writes."""
import argparse, json, os, re, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def git(path,*args):
    env={**os.environ,'GIT_OPTIONAL_LOCKS':'0','GIT_TERMINAL_PROMPT':'0'}
    try:
        p=subprocess.run(['git','-C',str(path),*args],capture_output=True,text=True,timeout=20,env=env)
        return p.stdout.strip() if p.returncode==0 else None
    except (OSError,subprocess.TimeoutExpired):
        return None

def normalize_remote(value):
    if not value: return None
    v=re.sub(r'^git@github\.com:', 'https://github.com/',value.strip(),flags=re.I)
    if not re.fullmatch(r'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',v,re.I): return None
    return v.removesuffix('.git').lower()

def inspect(workspace,repo):
    base=workspace.resolve(); path=(base/repo['localPath']).resolve()
    result={'repository':repo['name']}
    if not path.is_relative_to(base): return {**result,'state':'PATH_OUTSIDE_WORKSPACE'}
    if not path.is_dir(): return {**result,'state':'MISSING'}
    top=git(path,'rev-parse','--show-toplevel')
    if not top or Path(top).resolve()!=path: return {**result,'state':'NOT_REPO_ROOT'}
    branch=git(path,'symbolic-ref','--short','HEAD'); commit=git(path,'rev-parse','HEAD')
    status=git(path,'status','--porcelain','--untracked-files=normal')
    actual=normalize_remote(git(path,'config','--get','remote.origin.url'))
    expected=normalize_remote(repo['remote'])
    checks={'branchMatchesObserved':branch==repo['observedDefaultBranch'],'originMatches':bool(actual and actual==expected),'clean':None if status is None else not bool(status),'hasCommit':bool(commit)}
    return {**result,'state':'LOCAL_CHECKED' if all(checks.values()) else 'REVIEW','branch':branch,'commit':commit,'checks':checks}

def main():
    p=argparse.ArgumentParser();p.add_argument('--workspace',type=Path,required=True);p.add_argument('--registry',type=Path,default=ROOT/'01-registry/repositories.json');a=p.parse_args()
    if not a.workspace.is_dir(): p.error('workspace directory does not exist')
    if not a.registry.is_file(): p.error('local registry missing; see 01-registry/README.md')
    repos=json.loads(a.registry.read_text(encoding='utf-8'))['repositories']
    items=[inspect(a.workspace,r) for r in repos]
    print(json.dumps({'scope':'local-read-only','remoteFreshness':'NOT_CHECKED','results':items},indent=2))
if __name__=='__main__': main()

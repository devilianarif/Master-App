# R26–R27 Workspace and Repository Manager — REVIEW

Local Python 3.9+ and Git. Run from Master root. Copy the private registry locally to the ignored path 01-registry/repositories.json. No credentials embedded. Select an existing workspace directory, preferably outside Master.

```powershell
python 14-automation/workspace_manager.py --workspace "D:/Master-Workspace"
python 14-automation/workspace_manager.py --workspace "D:/Master-Workspace" --clone example-app
python 14-automation/workspace_manager.py --workspace "D:/Master-Workspace" --clone example-app --execute
python -m unittest discover -s 18-testing-qa -p test_workspace_manager.py -v
```

Default operations read local registry and Git state only. Explicit single-project clone reserves a new folder and uses observed branch (including legacy names), no recursive submodules, no branch creation on GitHub, no pull/push/reset. Verify remote access, disk capacity and expected checkout size manually before execution; free bytes shown are informational, not a size guarantee. Failed clone may leave reserved or partial folder; inspect manually, no auto-delete/retry. Git credentials, Git configuration and trusted remote content remain local prerequisites. GitHub HTTPS URLs only, one-level relative folder names, case-insensitive duplicates rejected. Existing SSH origins may be marked REVIEW because exact HTTPS comparison is used. No remote freshness or production certification. Do not run on untrusted/shared writable folders. Actual authenticated network clone and Windows QA pending.

Local isolated QA: 9/9 (real local Git for status, mocked network failure). Tested blobs: workspace_manager.py 4dac3b9ca17b9fa9a79df867ff26f4ae51725b1e; test_workspace_manager.py 94690a708bba6a4ae0b61a26dd522aa4f1c4264a. Private registry accepted in local fixture; real project paths not accessed. No private registry included in Git. All existing ACC/HOLD preserved.

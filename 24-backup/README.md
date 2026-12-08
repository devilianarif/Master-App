# Backup Center — REVIEW
For applications, games, tools, prototypes, scripts and documents without their own Git repository. Keep raw backups in local/ initially. After Master visibility is PRIVATE, scan and review exact contents, verify rights, remove credentials, caches, generated builds and restricted datasets, then explicitly approve staging to <kind>/<id>/latest/. The policy helper only plans eligibility; it does not copy, delete or push files. Never publish restricted material; Git history retains old commits even when a working-tree backup is replaced.
One active verified backup per project (rolling); record source timestamp, version, file hashes, scope, restore instructions and validation. Do not overwrite the last valid backup before the new backup is verified and restorable. Use separate ignored local staging; do not copy nested .git directories. Large Unity assets require size review and suitable private storage/LFS where approved. Preserve original project folders. No auto-deletion or force-push.

## R25 Local backup reference (Python 3.9+)

Run from Master repository root:
```powershell
python 24-backup/backup_local.py backup "D:/Projects/MyTool" tool my-tool
python 24-backup/backup_local.py verify 24-backup/local/tool/my-tool/latest.zip
python 24-backup/backup_local.py restore 24-backup/local/tool/my-tool/latest.zip "D:/Recovery/MyTool"
python -m unittest discover -s 18-testing-qa -p test_backup_local.py -v
```

Default destination is ignored local storage. Verify every ZIP entry against SHA-256 manifest before atomic replacement. Restore requires a new destination. Close source editors and stop writes before taking a backup; this is not a filesystem snapshot. Excludes common secret and build paths, but does not perform complete secret scanning or licensing checks. Do not treat an archive as safe to publish. ZIP content is not encrypted. Limit: 512 MiB and 20,000 eligible files; large Unity projects need separate reviewed storage. Exclusions are heuristics; verify actual restore completeness, especially for directories named Library or Build. Empty folders and original file permissions/timestamps are not preserved. Failed restore may leave partial new folder; inspect before retrying. If interrupted with a stale lock, verify no process is running before removing lock manually. No automated upload, Git operations, or deletion of source. Windows/native QA and actual project restore remain REVIEW.

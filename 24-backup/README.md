# Backup Center — public archive + private recovery

Status: ACC for the storage-routing policy, 12 December 2026. This does not automatically approve any individual project's contents for publication.

## Routing rules

1. **Project already has its own GitHub:** that repository remains the canonical source. Master-App stores only a public-safe index/checkpoint pointer unless a separate snapshot is explicitly requested.
2. **Project has no GitHub:** use 24-backup/public-archives/<kind>/<project-id>/ when the user explicitly approves public visibility and the exact files have been reviewed.
3. **Code, manuscripts, game data or assets exceed Google Sheets:** store the actual files in GitHub/Drive; Sheets retain metadata, status, links, hashes and checkpoints. Never paste large source/code/assets into spreadsheet cells.
4. **Private/restricted content:** use the owner-only Drive library or the project's authorized private repository. Master-App GitHub is public and must never hold credentials, tokens, personal data, private transcripts, private datasets or third-party material without compatible rights.
5. **Large binaries:** use private Drive or an approved Git LFS/object-storage route when GitHub file limits or repository performance make normal Git blobs unsuitable. Keep a manifest and verified pointer in Master-App.
6. **Reusable code vs project backup:** full project snapshots belong in the archive. Only small, independently useful, reviewed components are extracted into 03-code-library, 05-design-system, 06-components, 12-asset-library or 16-agent-skills. Do not duplicate the whole app into the reusable library.

## Public archive layout

24-backup/public-archives/<kind>/<project-id>/
- README.md — project identity, source of truth, scope and recovery notes.
- latest.json — small pointer to the newest verified immutable snapshot.
- snapshots/<UTC timestamp>-<source commit>/manifest.json — file inventory and SHA-256 hashes.
- snapshots/<UTC timestamp>-<source commit>/source/ — source files and required configuration templates.
- snapshots/<UTC timestamp>-<source commit>/assets/ — approved assets.
- snapshots/<UTC timestamp>-<source commit>/qa/ — test evidence and known limits.
- snapshots/<UTC timestamp>-<source commit>/restore.md — restore and rebuild instructions.

Do not replace or delete an older snapshot when creating a new one. Create a new immutable snapshot, verify it, then update only the small latest.json pointer. Git history remains append-only.

## Required manifest

Every snapshot records: schema version, stable project ID/name/kind, source repository or local origin, source branch/commit/version, created time, visibility classification, explicit owner approval, content review, license/ownership and attribution, file paths/sizes/SHA-256/MIME, excluded paths and reasons, dependencies/toolchain versions, entry points, build/recompile commands, test results, restore instructions, limitations and previous snapshot ID.

Keep secret values out of manifests. Environment variable names may be listed; their values never are.

## Rebuild and lifecycle

- Preserve source, lockfiles/manifests, required assets, project settings and documented build toolchain. A compiled output alone is not a rebuildable backup.
- For Unity, normally preserve Assets/, Packages/manifest.json, Packages/packages-lock.json, ProjectSettings/ and custom source; regenerate cache/build folders only after checking the project's actual dependencies.
- For Light Novel projects, preserve manuscript/source files, canon references, metadata and their stable IDs; Sheets contain links/indexes rather than full chapters or large documents.
- Statuses: ACTIVE, VERIFIED, REBUILDABLE, ARCHIVED, DEPRECATED, HOLD, DELETE-PENDING.
- Unused projects are archived/deprecated first. Recompile/rebuild from a verified snapshot when needed.
- No automatic deletion. Deletion requires explicit user approval, reference/dependency checks and confirmation that a valid recovery copy exists. Never delete the canonical source.

## Gate

The planner only decides eligibility; it does not copy, upload, delete or push files. Before publishing: scan exact content, verify ownership/license/third-party notices, remove secrets/private data, verify manifest/hashes and test a restore into a new folder. A public archive is not automatically an open-source license grant. The user's public-reuse approval applies only to their own rights-cleared materials in the explicitly reviewed snapshot.

## Existing local backup utility (R25)

Run from Master repository root:

    python 24-backup/backup_local.py backup "D:/Projects/MyTool" tool my-tool
    python 24-backup/backup_local.py verify 24-backup/local/tool/my-tool/latest.zip
    python 24-backup/backup_local.py restore 24-backup/local/tool/my-tool/latest.zip "D:/Recovery/MyTool"
    python -m unittest discover -s 18-testing-qa -p test_backup_local.py -v

This utility creates local ignored ZIP backups only; it does not upload or push. It verifies ZIP entries against SHA-256 before atomic replacement. Restore requires a new destination. Close source editors and stop writes first; this is not a filesystem snapshot. It excludes common secret/build paths but does not perform complete secret or license scanning. ZIP content is not encrypted. Limit: 512 MiB and 20,000 eligible files. Empty folders and original file permissions/timestamps are not preserved. Windows/native QA and actual project restore remain REVIEW.

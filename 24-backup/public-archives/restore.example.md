# Restore / Recompile Template

1. Create a new empty destination; never restore over the original project.
2. Verify snapshot ID, source commit, file count, total bytes and SHA-256 for every file against manifest.json.
3. Check dependency/toolchain versions. Restore packages from recorded lockfiles; do not silently upgrade.
4. Review excluded paths and missing external assets. A snapshot is not complete if required assets were excluded.
5. Rebuild using the documented entrypoint and commands.
6. Run the listed tests and compare the result with the recorded QA scope.
7. Record the restore/recompile date, environment, exact test outputs and remaining limitations.
8. Only then update latest.json to point to this snapshot.

Never delete the original source or older snapshots during restore. A restore test does not automatically approve production release.
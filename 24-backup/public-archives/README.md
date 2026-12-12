# Public Project Archives

This directory is for user-approved public backup snapshots of applications, games, tools, prototypes, scripts and documents, especially projects without their own GitHub repository or files that cannot fit in spreadsheet cells.

Master-App is public. Do not put private/restricted data, credentials, tokens, personal data, raw conversations, third-party assets without compatible rights, or any material the owner has not approved for public use here.

## Per-project structure

- <kind>/<project-id>/README.md
- <kind>/<project-id>/latest.json — pointer only, not the backup itself; see latest.example.json.
- <kind>/<project-id>/snapshots/<UTC timestamp>-<source commit>/manifest.json
- source/, assets/, qa/, restore.md under each immutable snapshot.

Use lowercase kebab-case stable IDs. Keep original source layout. Create a new snapshot instead of replacing old content. Verify hashes and test restore into a new folder before updating latest.json.

Apps with their own GitHub keep their own repository as canonical. Master-App is a backup destination, not a forced runtime dependency. Large binaries that do not fit normal Git storage belong in the owner-only Drive library or an approved LFS/object-storage location; put their verified pointer and SHA-256 in the manifest.

See ../README.md for routing, lifecycle and recompile policy. The public archive is not automatically an open-source license grant; use only user-owned, rights-cleared material approved for this snapshot.
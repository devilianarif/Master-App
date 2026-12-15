# Checkpoint and incremental patch workflow — approved operating principle

Scope: all project families (Unity/game, web, desktop, scripts, connectors and AI engines). This is a workflow reference, not a production release, framework conversion, or automatic migration. Existing ACC/LOCK/HOLD and governance remain authoritative.

## Context and checkpoint
- At each substantive update, record project identifier, source/baseline version and hash if available, discussion and decisions, ACC/HOLD, reasons, changed files, results/evidence, open risks, rollback and next action. Update one canonical project context; retain relevant history without repeating it.
- Keep actual project context and private inventories in an authorized private workspace; this public repository contains only generic templates, sanitized patterns and eligible reusable references.
- Distinguish proposed, approved design, implemented, tested and released states. Never represent a discussion or static audit as runtime verification.
- Register reusable knowledge by scope (universal, stack-specific, project-specific); review provenance, license, security, compatibility and regression before promoting source into the code library. Reuse selectively via pinned references; never force adoption.

## Incremental code and configuration
Preserve existing valid APIs, names, serialized fields, formulas, paths, asset references and behavior. Prefer the smallest understandable change; expose tunable values via native configuration (e.g. Unity Inspector bool/enum/int/float, optional asset references), with safe defaults and bounds. Keep experimental options separate from approved defaults. Coordinate terminal states and independent pause owners; guard duplicate actions and missing optional resources.

## ZIP patch workflow
For projects without connector access, keep the original archive local or in an authorized private workspace. Use a separate work copy. If the source changes, obtain the latest archive and compare before applying patches. A patch contains only additions/modified files and a manifest with relative paths, baseline and output hashes, scope, instructions and rollback. Preserve Unity .meta/GUID, serialized references and existing repository .git. Do not include credentials, nested .git, caches or unrelated private material. Verify conflicts before any overwrite; stop on mismatched baseline. Keep one active verified rolling local backup outside the project tree, retain last good backup until new backup is verified. Test on the actual target runtime; inspect Git diff before authorized commit/push. No force-push or unapproved deletion.

## Storage policy
Follow [Governance](../00-governance/POLICY.md) and [Backup Center](../24-backup/README.md). Raw project archives, private checkpoints and third-party source stay out of the public repository. Remote backup requires appropriate private storage, rights review, secret scan, exact scope approval and restore validation. Do not treat chat attachment availability as a durable backup.

Master changes remain main-only; no project migration or production release is authorized by this document.

## Universal release naming — LOCK (2026-12-09)
Use only the application/component name and its canonical numeric version in user-facing app titles, release names, downloadable filenames, folders and version labels (for example App 1.2.3, App_1.2.3.zip). Do not append Candidate, RC, Beta, Alpha, Preview, Draft, Test, Final or similar readiness/revision suffixes to newly delivered version artifacts. Preserve each project's existing numeric version scheme; do not change numbering just for naming cleanup. Keep QA/readiness and ACC/HOLD/LOCK in separate metadata/checkpoints/status indicators, never imply production approval merely from a clean filename. For actual code changes increment the normal version according to project policy; for filename-only correction retain version and verified bytes. Update canonical references atomically; retain historical checkpoints, protected archived originals and immutable Git history. Apply this rule to all current and future app/game/engine/connector/template work, not as permission to migrate or deploy unrelated projects. MAIN ONLY.


## Master context ledger — LOCK (2026-12-12)
Every meaningful topic and decision is recorded when it occurs, not only at feature completion. Update the [Master Context Ledger](MASTER-CONTEXT-LEDGER.md) and the project's detailed checkpoint together. Keep a chronological append-only history; correct stale values by marking them superseded and citing the live source, never by deleting the earlier record. On resume, read the ledger, read the latest project checkpoint, and verify the live repository/manifest before continuing. Follow the [Master Context and Checkpoint Protocol](MASTER-CONTEXT-AND-CHECKPOINT-PROTOCOL.md).

Because this repository is public, the ledger is a sanitized index. Full private implementation details and actual data stay in the project's authorized private repository/storage. A GitHub commit is a source/context checkpoint, not proof that local IndexedDB, media or runtime data was backed up.


## Universal release regression gate — LOCK (2026-12-15)
Follow [Release Regression Guard](../16-agent-skills/release-regression-guard/SKILL.md) on every incremental change. Required sequence: verified baseline and scope → precise patch → complete candidate syntax/structure/build preflight → impacted regression tests → integration/CI evidence → atomic version/source/checkpoint commit when gates permit → safe local activation and served-version/UI verification → Learning & Lock. Do not bypass HOLD, ship known invalid code, or equate source PASS with runtime/UI PASS. Report exact missing gates; preserve last-known-good runtime and existing user data. All agents including Dot and scheduled workflows must apply this rule on resume.

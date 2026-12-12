# Governance — REVIEW
Existing ACC/LOCK decisions remain authoritative. Migration and production release HOLD remain effective. MAIN ONLY for Master development; legacy branch names are observed, not changed.
- Inventory repositories read-only. No automatic clone, migration or forced cross-app updates.
- Promote shared code only after provenance, license, security, dependency and regression review.
- Keep private source, actual datasets, credentials, proprietary assets and project registry out of public repositories.
- Maintain one canonical implementation per module; pin version and source commit.
- Shared modules are optional; no mandatory AI runtime for games or offline tools.
- No destructive Git operations or unapproved cross-project writes.

## Universal release naming — LOCK (2026-12-09)
Use only the application/component name and its canonical numeric version in user-facing app titles, release names, downloadable filenames, folders and version labels (for example App 1.2.3, App_1.2.3.zip). Do not append Candidate, RC, Beta, Alpha, Preview, Draft, Test, Final or similar readiness/revision suffixes to newly delivered version artifacts. Preserve each project's existing numeric version scheme; do not change numbering just for naming cleanup. Keep QA/readiness and ACC/HOLD/LOCK in separate metadata/checkpoints/status indicators, never imply production approval merely from a clean filename. For actual code changes increment the normal version according to project policy; for filename-only correction retain version and verified bytes. Update canonical references atomically; retain historical checkpoints, protected archived originals and immutable Git history. Apply this rule to all current and future app/game/engine/connector/template work, not as permission to migrate or deploy unrelated projects. MAIN ONLY.


## Master context and checkpoint continuity — LOCK (2026-12-12)
Every substantive discussion, topic change, requirement, decision, ACC/HOLD/LOCK change, implementation, audit, blocker and next action must be recorded in the [Master Context Ledger](../21-documentation/MASTER-CONTEXT-LEDGER.md) and the relevant project's authoritative checkpoint. The ledger is chronological and append-only; do not erase or silently rewrite history.

This repository is public. Store only public-safe summaries here. Full technical detail, private inventories, source, credentials, user data, media and runtime datasets must remain in the appropriate private project repository or local/private backup. The project checkpoint and the Master-App index must both be committed to their authorized GitHub repositories. Git history is not a substitute for a verified backup of local runtime data.

Use the [Master Context and Checkpoint Protocol](../21-documentation/MASTER-CONTEXT-AND-CHECKPOINT-PROTOCOL.md) at every handoff. Verify each application's own manifest/package/source version; never transfer a version number between unrelated applications. MAIN ONLY unless explicitly authorized otherwise.

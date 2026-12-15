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


# Visual Asset Production Policy — HARD LOCK

Effective: 2026-12-12
Authority: direct user instruction. Applies to Master-App, Master Game, Master Light Novel, CDS, and all current/future projects routed through these Masters.

## Mandatory production methods
1. All newly created visual deliverables must be produced as either:
   - a wireframe/layout authored directly as structured layout/design, or
   - an SVG and/or PNG authored programmatically with Python.
2. Python-created SVG is preferred for scalable vector diagrams, UI layouts, icons, charts, maps, flow diagrams and clean line art. Python-created PNG is used for raster output, pixel art, texture/layout previews or when PNG is specifically required.
3. Preserve the editable source where applicable (Python source and/or SVG), and record output path, version, dimensions, purpose, provenance and relevant dependencies.
4. A wireframe is a design/specification artifact, not proof that a production asset, animation, runtime scene or final illustration exists. Keep design approval, asset production and runtime QA as separate statuses.
5. Existing approved assets and user-supplied references may be inspected or reused within their permissions. Do not overwrite, regenerate, or replace ACC/LOCK assets without explicit scope and authorization. Maintain source, license/rights and provenance.

## Absolute prohibition
- GPT ImageGen / image_gen / DALL·E image-generation features are prohibited for every project and every image task.
- Never invoke the GPT image-generation tool, directly or indirectly, for concepts, mockups, wireframes, covers, sprites, textures, UI, icons, diagrams, storyboards, backgrounds or any other image.
- Do not use GPT-generated imagery as an intermediate, final, placeholder or reference replacement.
- If a visual cannot be produced to the required quality with wireframe/layout or Python-authored SVG/PNG, report the limitation and stop for direction. Do not bypass this rule with image generation.

## Scope and protection
Applies across all themes, modes, game assets, novel assets, app UI, branding, documentation, educational visuals and future projects. Preserve existing ACC/HOLD/LOCK, canon, original artwork, dimensions, palette, pivot, anatomy, typography and source-file contracts. A new direct user instruction is required to change this prohibition.

## QA
- Validate the SVG structure and render the PNG where applicable; inspect dimensions, clipping, text legibility, alignment, palette, transparency and output integrity.
- Keep wireframe/layout previews separate from production-ready assets.
- Record actual tests only; do not claim visual/runtime QA from source inspection alone.


## Universal release regression guard — LOCK (2026-12-15)
All agents and project workflows must apply [Release Regression Guard](../16-agent-skills/release-regression-guard/SKILL.md) before source edits, feature integration, updater changes and releases. Validate the complete affected candidate, preserve ACC/HOLD/LOCK and last-known-good data, prevent known syntax/build/regression failures from reaching a release, and distinguish source, CI, runtime and UI evidence. This is a mandatory operating rule, not a migration/deployment authorization. Record a regression and Learning & Lock checkpoint for recurring failures; never bypass a safety HOLD.

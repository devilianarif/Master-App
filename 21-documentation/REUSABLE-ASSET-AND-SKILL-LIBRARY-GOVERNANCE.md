# Reusable Asset and Skill Library Governance

Status: ACC as a Master-App universal storage and curation policy, 2026-12-12. Existing individual assets remain at their recorded status; this policy does not promote REVIEW material into production.

## Purpose

Keep proven, useful code and design work available for reuse without coupling applications, copying entire projects, damaging approved themes, or losing source provenance.

## Canonical library locations

- 03-code-library/: language-specific utilities and reference code (CSS, HTML, JavaScript, TypeScript, C#, Java).
- 05-design-system/: neutral global CSS, tokens, typography, layout foundations, theme adapters and versioned theme references.
- 06-components/: reusable components grouped by platform/engine and behavior.
- 12-asset-library/: icons, SVG, images, audio, video, fonts, sprite sheets and other binary assets.
- 16-agent-skills/: portable skills and workflows (SKILL.md) that teach an AI how to discover, validate and apply reusable assets.
- 03-code-library/catalog.json: machine-readable asset index. The index points to canonical files; it is not a second copy of the source.

Do not create a new repository for these assets while the existing Master-App library structure is suitable.

## What qualifies

1. Code with a clear reusable contract and bounded inputs/outputs.
2. CSS global foundations and design tokens that are namespaced, accessible and opt-in.
3. Theme packages with documented palette, typography, spacing, semantic states and component behavior.
4. UI components with responsive behavior, keyboard/accessibility behavior and clear dependencies.
5. Utilities, validation helpers, adapters and engine modules with tests.
6. Prompts, agent skills, QA workflows and automation procedures that are portable and safe.
7. Visual/media assets only with original source, ownership/license, dimensions/format and usage restrictions recorded.

## Required metadata for every catalog entry

- Stable ID, name, type/category and short purpose.
- Canonical path, source project/repository, branch main, source commit/blob SHA and version when available.
- License/permission status and attribution requirements.
- Dependencies, runtime/platform and compatibility range.
- Scope: universal, platform-specific, engine-specific or project-specific.
- Status: DISCOVERED, REVIEW, VERIFIED, ACC, HOLD, DEPRECATED or REJECTED.
- QA evidence: test name/scope/result/date and remaining limitations.
- Usage notes, integration instructions and rollback/removal notes.
- For visual assets: original source, hash, dimensions, font license or asset license, and attribution.

If provenance or license is unknown, mark it UNSPECIFIED / NO LICENSE GRANT. A source repository with no license is not automatically open source. Master-App is PUBLIC. In addition to generic references, it may host a project archive only when the user explicitly approves public visibility and the exact contents are reviewed for ownership, license, third-party notices, secrets and restricted data. Public archive approval does not authorize private transcripts, credentials, personal data or third-party assets. The user's public-reuse permission applies only to user-owned, rights-cleared materials in that reviewed snapshot. Keep private/restricted assets in the owner-only Drive library or authorized private source repository.

## Project backup archive vs reusable library

A full application/game/novel snapshot is stored in 24-backup/public-archives/<kind>/<project-id>/ only after public approval and exact-content review. The original project repository remains canonical when one exists. Apps without their own repository may use an immutable Master-App snapshot plus a latest.json pointer. Large files that exceed normal Git storage constraints should use the private Drive library or an approved LFS/object store and keep a hash/link in the manifest. Spreadsheet cells store indexes and pointers, not code or binary payloads. Preserve each snapshot; mark unused projects ARCHIVED/DEPRECATED before any deletion. No auto-delete; deletion requires explicit approval and a verified recovery copy.

The archive keeps the full project structure for recovery/recompile. The reusable library stores only the smallest independent reusable units, with separate provenance and QA. A project archive does not automatically promote its contents into the reusable library.

## Promotion gates

- DISCOVERED: found in a project; no reuse claim.
- REVIEW: extracted or documented; inspected, but one or more checks remain.
- VERIFIED: source, permission, dependencies, security and declared QA scope are verified for the stated compatibility target.
- ACC: user approves the asset or package for its stated reuse scope. ACC does not mean every destination app is integrated or tested.
- HOLD: blocked by license, dependency, conflict, missing evidence or user instruction.
- DEPRECATED: retained for history, not recommended for new integrations.
- REJECTED: not reusable or unsafe; retain a short reason without retaining prohibited content.

Do not conflate library status with project decision, implementation, QA, capture or backup status.

## Global CSS and theme rules

- Global CSS is a neutral foundation, not a universal visual identity.
- Use a root namespace such as .master-ui or a project-specific host selector. Avoid unscoped selectors that can leak into another app.
- Use design tokens for color, typography, spacing, radius, motion and elevation. Map semantic states (success, warning, danger, disabled, focus) separately from decorative colors.
- Respect prefers-reduced-motion, keyboard focus, responsive constraints, contrast and native control behavior.
- Keep each application's approved brand, palette, typography, layout and interaction in its own theme adapter/profile.
- A destination app consumes only the tokens/components it needs. No global theme replacement, blanket CSS import or mass migration.
- Preserve app-specific ACC/HOLD/LOCK. If the existing theme conflicts, adapt the reusable foundation rather than changing the app's approved theme.

## Reuse workflow

1. Discover candidate in the source project and inspect the actual source, not a screenshot or summary.
2. Identify the exact version/commit, license, owner, dependencies, data access, security implications and project-specific assumptions.
3. Copy only the smallest reusable unit; never move or overwrite the source.
4. Remove secrets, endpoints, credentials, personal data and project-specific business data.
5. Add tests or a reproducible fixture and a minimal example. Record what was and was not tested.
6. Add the catalog entry with stable ID, provenance and status.
7. Review the library item in isolation; mark VERIFIED only for the tested scope.
8. For each destination project, inspect its architecture, framework, theme, ACC/HOLD/LOCK and version. Adapt through an explicit adapter or wrapper where possible.
9. Test the destination integration separately; never infer destination QA from source-project QA.
10. Record source and destination links/SHAs, result, rollback path and lessons in the relevant Master.

## Agent skill contract

A skill in 16-agent-skills/<skill-name>/SKILL.md must be portable and include:
- when to use and when not to use it;
- required inputs and source-of-truth locations;
- safe step-by-step workflow;
- permission/license and security checks;
- compatibility and test requirements;
- output format and evidence;
- stop/HOLD conditions;
- examples that do not leak private project data.

Skills should teach and guide; they must not silently install dependencies, run arbitrary scripts, rewrite a project's theme, alter source files or publish assets.

## Security and privacy

Never put credentials, private conversation transcripts, proprietary datasets, personal data, private source files or secrets in public repositories or generic skills. Keep private project-specific modules in their authorized repositories. Public Master-App content must remain sanitized and generic.

## Initial inventory (12 Dec 2026)

These are existing Master-App reference files, not production-approved universal assets. Their current state remains REVIEW until individual QA and permission/license checks are completed:

- 03-code-library/css/reference.css — neutral CSS example.
- 03-code-library/javascript/normalize-progress.mjs — numeric progress normalization helper.
- 03-code-library/typescript/result.ts — transport-neutral result type.
- 05-design-system/global-css/tokens.css — scoped neutral token foundation.
- 05-design-system/global-css/loading.css — minimal loading reference.
- 06-components/web/components.css — scoped web component styles.
- 06-components/web/component-lab.html — reference demo.

The Master-App repository is public and does not currently declare a repository-wide license. These generic reference files are visible publicly but have no explicit license grant; do not present them as open source or redistribute them. Do not add private project code here. Owner-authorized reuse across the user's own projects still requires provenance and destination review.

## Pilot boundary

The 2026-12-12 pilot is limited to Master-App documentation, catalog/skill scaffolding and its existing Master-App spreadsheet. No production app source, approved theme, external repository, Master Game or Master Light Novel source is changed by this policy rollout.

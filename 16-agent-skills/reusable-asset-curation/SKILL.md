---
name: reusable-asset-curation
description: Discover, audit, package, document and safely reuse code, CSS themes, components, utilities, prompts and agent skills across authorized projects without damaging source baselines.
---

# Reusable Asset Curation

## When to use

Use when a project contains code, CSS, design tokens, themes, components, helpers, prompts, workflows or automation that may be useful in another authorized project, or when the user asks to build or maintain the shared reusable library.

Do not use to copy an entire application, migrate a project without approval, rebrand an app, install arbitrary dependencies, or redistribute code with unknown permissions.

## Sources of truth

- Read 21-documentation/REUSABLE-ASSET-AND-SKILL-LIBRARY-GOVERNANCE.md.
- Inspect 03-code-library/catalog.json.
- Canonical locations: 03-code-library/, 05-design-system/, 06-components/, 12-asset-library/, 16-agent-skills/.
- The source project's repository, documents and ACC/HOLD/LOCK remain authoritative.
- Use only main; never create a branch. Do not force-push, reset or overwrite history.

## Workflow

1. Identify the source project, exact file, version, commit/blob SHA and original purpose.
2. Read the actual source and its dependencies. Do not infer implementation from screenshots, descriptions or memory alone.
3. Check ownership, license, attribution, privacy, secrets, credentials, telemetry, network access, filesystem access and destructive behavior.
4. If the license or permission is unknown, mark UNSPECIFIED / NO LICENSE GRANT. Master-App is a public repository with no repository-wide license: only sanitized generic examples belong here. Do not copy private/proprietary source code or data into it, and do not redistribute third-party code without a compatible license. Keep private assets in their authorized private source repository or private Drive storage.
5. Classify scope: universal, platform-specific, engine-specific or project-specific. A project-specific asset may be learned from, but must not be presented as universal.
6. Extract only the smallest useful unit. Keep the original source untouched; never move or overwrite an ACC artifact.
7. Remove secrets, private data, project IDs, user content and hard-coded production endpoints.
8. Add tests or a reproducible fixture and a minimal example. Record what was and was not tested.
9. Update the catalog with stable ID, source, commit, license, dependencies, compatibility, status and QA evidence.
10. Use REVIEW until source, permission, dependency, security and declared tests are verified. VERIFIED applies only to the exact tested scope. User approval is still required for ACC reuse.
11. Before integrating into another project, inspect its architecture, framework, theme, version, data model and ACC/HOLD/LOCK. Prefer a small adapter or wrapper.
12. Test the destination integration independently. Record exact tests and failures; source QA is not destination QA.
13. Provide a rollback/removal path and update the relevant Master checkpoint.

## Global CSS and themes

- Scope selectors under a namespace or host root.
- Prefer design tokens and semantic state tokens over hard-coded colors.
- Keep neutral global foundations separate from application-specific themes.
- Never apply a theme globally or override an approved theme without explicit scope approval.
- Respect reduced motion, focus visibility, contrast, responsive layouts and native controls.

## Components and code

- Define inputs, outputs, events, errors, side effects and dependencies.
- Keep helpers deterministic and transport-neutral where possible.
- Do not put secrets in error messages or logs.
- Avoid hidden global state and app-specific assumptions.
- Include empty/loading/error/disabled states where relevant.
- Use tests that cover normal, edge, invalid and unknown inputs.

## Stop / HOLD conditions

Stop and report HOLD if source provenance is unclear, license/permission is incompatible, dependencies are unknown or unsafe, tests cannot run, code touches credentials/private data, destination ACC conflicts, or the requested integration would change scope.

## Output

Return a concise catalog record, source reference, status, QA evidence, compatibility, license/permission, integration notes, rollback and next action. Never claim universal compatibility based on one app.

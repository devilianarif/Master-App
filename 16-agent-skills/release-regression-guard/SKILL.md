---
name: release-regression-guard
description: Mandatory universal preflight, regression, integration, safe activation and Learning & Lock gate for every code, UI, feature, updater, dependency, asset or configuration release.
version: 1.0.0
---
# Release Regression Guard — LOCK

Applies to ChatGPT, Dot, coding agents, automation agents and human-assisted workflows using Master-App, across all current and future apps, games, engines, connectors, desktop/panel and web/native surfaces. Read this skill on resume and before editing or releasing. It does not authorize unrelated modifications, production deployment or override existing ACC/HOLD/LOCK. Use only authorized main branches; no force push, reset, stash, destructive recovery, secret transfer, cache/data wipe or cross-app version coupling.

## 1. Baseline and scope
- Resolve live repository, authorized branch, exact HEAD, current manifest and actual runtime identity. Read project instructions, latest checkpoint and protected decisions. Distinguish discussion, preview, implementation and release.
- Inspect exact affected source and call sites, dependencies, generated outputs, UI states, persistence and integration contracts. Establish the last-known-good baseline and existing test failures before changes. Avoid broad rewrites and duplicate controls. Map affected tests and risks; preserve approved functionality and data.
- Batch related small changes to reduce repeated release churn. Audit modified boundaries rather than repeatedly scanning unrelated files; expand to downstream dependencies when risk warrants it.

## 2. Safe implementation and source preflight (mandatory for every source change)
- Use precise, unique, structurally valid insertion anchors. Assert expected match counts; stop on zero, ambiguity or drift. Never globally replace the first closing HTML tag or inject raw multiline CSS/JS into an embedded JS string/template, JSON, generated export or unrelated document. Prefer DOM/AST-aware editing or explicit scoped markers verified outside scripts, comments and strings.
- For standalone or generated HTML, parse every executable script using the target JS parser (classic script vs module as appropriate), parse every JSON script, verify closing document/style/script boundaries, duplicate IDs, CSS scoping and required anchors. Validate actual assembled output, not just fragments. For TS/JS use project syntax/typecheck/build; for other stacks use their native compiler/parser. Include generated files, runtime entrypoints, dependency manifests and extension packages relevant to the change.
- Check manifest/package/version consistency, paths, exports/imports, unresolved symbols, dependency compatibility, whitespace/diff and unintended changes. Validate theme/viewport and shared component boundaries when affected. Never increment a release manifest alone to disguise broken code.
- Add a regression test for the exact failure mode, including negative fixture where practical (e.g. literal closing tag inside an export string, multiple anchors, malformed syntax). Run focused tests plus impacted existing suite and project release/build gate; a mock/isolated test is not native/browser proof.
- Test candidates before publishing to main. If an existing working tree is unavailable, use an isolated checkout/candidate or approved runner; if required native tools cannot run, label the limitation and HOLD activation/release. Do not bypass validation just to get an update into the user's PC.

## 3. Integration, runtime and visual gates
- For changed features verify event/action → state → persistence → reload/recovery and error paths. Cover affected Desktop/Panel, themes, keyboard, viewport, accessibility and existing ACC flows. For UI fixes inspect actual rendered geometry, overflow, overlap, dock visibility and control actions; screenshots or source alone are not functional proof.
- For auto-update validate clean/diverged/dirty/offline/wrong origin, port/lock ownership, candidate source, compile, version consistency, active unsaved work, rollback and activation. Keep last-known-good served until candidate is valid and safe to activate. Never silently switch data schema or clear caches.
- Verify the actual running application's endpoint/health/served manifest against intended commit/version, then reload with saves protected and exercise the changed UI. Source version, server version, and browser version are separate evidence. Never equate HTML valid, compile passed, push succeeded, or READY log with visible UI success.
- Test failure or missing evidence remains explicitly open. Inspect CI run/job logs and distinguish infrastructure failure from code/test failure; do not claim CI PASS when skipped, pending or failed. Pre-existing unrelated failures need a documented baseline, impact assessment and explicit owner disposition, not a silent waiver.

## 4. Release gate and recovery
- Before any release commit/promotion: verify authorized scope, diff, source validation, targeted regression, relevant full build/QA and manifest match. A known syntax/build/required regression failure is a hard HOLD; do not publish a broken release to main. Where full native validation is unavailable, retain a safe candidate and report exact blockers; do not represent it as ready for release. Preserve source history and authorized checkpoint workflows without pretending a source-only commit is a release.
- Use atomic source + manifest + regression test + checkpoint commits where possible. Verify current HEAD and use non-force fast-forward/CAS protection; if concurrent changes appear, reconcile instead of overwriting. Verify resulting remote contents and CI. If published main is broken, make a minimal forward repair or safe authorized revert, preserve last-good source and protect runtime data. Never force the updater past its HOLD.
- Separate statuses: SOURCE PASS/FAIL, BUILD PASS/FAIL/NOT RUN, REGRESSION PASS/FAIL/NOT RUN, CI PASS/FAIL/PENDING/NOT RUN, RUNTIME ACTIVE/UNVERIFIED, UI PASS/FAIL/UNVERIFIED, RELEASE HOLD/READY/ACC. Only report PASS for actual scoped evidence; READY requires applicable gates, and ACC is reserved for user approval where required.

## 5. Learning & Lock and handoff
- Record root cause, trigger, affected surface, minimal fix, preventive rule, regression test, evidence, remaining limits and rollback in the private project checkpoint. Register only public-safe reusable lessons in Master-App append-only ledger.
- If the same class of bug repeats, audit and improve the common guard/patch process before stacking more features. Read this skill and latest authoritative project checkpoint at the start of resumed sessions, including Dot and scheduled agent runs. Use selective scope and avoid redundant audits; never skip a critical gate for speed.
- Record the actual files, commit, test command/count/outcome, active version evidence, unresolved work and next action. Git history is source backup only, never proof of local data backup.

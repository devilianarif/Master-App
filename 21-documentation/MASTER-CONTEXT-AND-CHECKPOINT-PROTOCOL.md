# Master Context and Checkpoint Protocol — LOCK

Status: operating rule for all current and future projects. This document defines continuity and recording behavior; it does not approve a migration, release, deployment, or cross-project write.

## 1. Master context is mandatory

Master-App is the central project-history index and continuity reference. Every substantive discussion must leave a durable record, even when no code changes. Record:
- new topic or topic switch;
- requirements, alternatives, criticism and decisions;
- ACC, HOLD, LOCK, REVIEW and their reasons;
- version/baseline corrections and source-of-truth evidence;
- implementation changes, changed files and commit identifiers;
- test results with the exact test scope (mock, isolated, source transform, local runtime, browser E2E);
- risks, blockers, rollback point, backup verification and next action.

Do not wait until a feature is complete. Create/update the context entry when a decision or meaningful change occurs, then append the implementation and QA outcome.

## 2. Two-layer storage; no loss of history

1. **Master-App context ledger:** chronological index of every project/topic, decision, status and next action. Each entry has a unique checkpoint ID and points to the detailed project checkpoint.
2. **Project's authoritative repository:** full technical checkpoint, source commits, test evidence, file paths, hashes, rollback and implementation detail. Private project details stay in that project's private repository.
3. **GitHub backup:** commit both the Master-App ledger/policy updates and the detailed checkpoint to the appropriate GitHub repository. Use the existing default \`main\` branch; no new branch unless explicitly authorized.
4. **Local/runtime backup:** browser IndexedDB, generated media, local databases and user files are not automatically backed up by Git commits. Keep a separate local/private backup, verify checksum and restore/readability, and record its exact status. Never claim a backup exists until the artifact has actually been created and verified.

This Master-App repository is public. Its ledger must contain useful, public-safe summaries and continuity pointers, not credentials, tokens, private user data, proprietary source, private media or raw local datasets. Full detail belongs in the project's private GitHub repository. Do not weaken this boundary to make a checkpoint look complete.

## 3. Append-only chronology

- Never replace, erase or silently rewrite a prior checkpoint.
- Add a dated entry or a new checkpoint file; link the new checkpoint as the latest authoritative context.
- When correcting a prior error, mark it as superseded and state the corrected value and evidence. Preserve the original record for audit.
- A checkpoint must identify its predecessor/scope, current source commit, baseline/version, branch, runtime/port where relevant, status, changed files, tests, backup state, blockers and next step.
- Separate discussion, decision, implementation, test and release. A mock PASS is never browser/runtime PASS.

## 4. Cross-session handoff

At the start of resumed work:
1. Read the Master-App context ledger and the latest relevant project checkpoint.
2. Inspect the live repository's default branch and latest commit.
3. Verify versions from their own manifests/package/source, not from an unrelated application, old conversation or filename.
4. Reconcile differences; keep the newer verified source and preserve older history.
5. Continue from the recorded next action and update both context layers after the work.

Do not ask the user to repeat context already present in the ledger/checkpoint. Do not infer completion from an earlier assistant report.

## 5. Application identity and version separation

Each application and each independently versioned component has its own identity and version source of truth. Never copy a version from a neighboring app or another extension.

For CDS, keep these identities separate:
- CDS Extension parent/package manifest version;
- CDS Full/Desktop UI version;
- CDS Mini/Panel UI version;
- Automation Controller extension version (a different application);
- Nexora Core version;
- Nexora Connector version.

A component's candidate version is not its active/approved version. Confirm the live manifest, package and registry before updating the matrix. Record status separately from numeric version.

## 6. Required checkpoint template

\`\`\`md
# CTX-<PROJECT>-YYYYMMDD-<SEQUENCE>
Date/time:
Topic(s):
Previous checkpoint:
Authoritative repository / branch / commit:
Application + component version matrix:
Baseline and protected decisions (ACC / HOLD / LOCK):
Discussion and user decisions:
Implemented changes / files:
QA evidence (exact scope and result):
Backup artifact / checksum / restore status:
Risks, unresolved issues and explicit non-claims:
Next action:
\`\`\`

## 7. Completion gate

A task is not "saved" until the relevant Master-App ledger entry and project checkpoint are committed to GitHub and the resulting commit URLs are verified. A runtime/data backup is not "done" until the actual backup artifact is present and its verification succeeds.


## Low-memory context and chat history
Follow [Context, Memory and Conversation-History Architecture](CONTEXT-MEMORY-AND-CHAT-HISTORY-ARCHITECTURE.md) for the separation between active resume cards, append-only topic archives, canonical artifacts, chat-history permissions and backup routing. Existing ACC rules and schemas remain authoritative until a scoped pilot is approved.


## Reusable asset capture
When a code/design/skill item is demonstrably reusable, record a pointer in the relevant project checkpoint and add a separate catalog entry under the approved Master-App library structure. Keep the source project unchanged. Record provenance, main commit/blob SHA, license/permission, dependencies, compatibility, tests and status. A reusable library entry is not automatically ACC for every destination project. Use the reusable-asset-curation skill and preserve destination ACC/HOLD/LOCK.


## Universal pre-release and repeat-failure prevention — LOCK (2026-12-15)
Read [Release Regression Guard](../16-agent-skills/release-regression-guard/SKILL.md) during every implementation handoff. Record source/build/regression/CI/runtime/UI evidence independently, and for defects record root cause, trigger, exact preventive test, protected baseline and unresolved gates. Known syntax/build/required regression failures block release; source-only evidence is not active-runtime or UI evidence. Keep all historical entries and private data boundaries intact.

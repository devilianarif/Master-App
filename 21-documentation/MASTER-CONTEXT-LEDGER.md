# Master Context Ledger

Append-only, chronological index for project history and cross-session continuity. This public repository contains only public-safe summaries; detailed private implementation records and data stay in authorized private project repositories.

See [Master Context and Checkpoint Protocol](MASTER-CONTEXT-AND-CHECKPOINT-PROTOCOL.md) and [Checkpoint and Patch Workflow](CHECKPOINT-AND-PATCH-WORKFLOW.md).

## 2026-12-12 — MA-CTX-20261212-001

**Project/topic:** CDS identity, version separation and mandatory checkpoint/history workflow.

**User correction and decision**
- Every substantive discussion, topic change, requirement, decision, ACC/HOLD/LOCK change, implementation, audit, blocker and next action must be recorded in Master-App context and backed by a GitHub checkpoint.
- History is chronological and append-only. Never silently overwrite an earlier checkpoint or treat stale conversation memory as the source of truth.
- Master-App is the central context index. The relevant project's own repository stores full technical details and evidence.
- This Master-App GitHub repository is public; only public-safe summaries belong here. Private technical details, credentials, user data, source archives and runtime data remain in authorized private storage.

**Version identity correction**
- CDS is the 1.1.x UI line; do not label CDS as Automation Controller 1.0.16.
- CDS Extension parent manifest, Full/Desktop UI, Mini/Panel UI, Automation Controller, Nexora Core and Nexora Connector are separate version identities.
- Current CDS source checkpoint reports Full/Desktop 1.1.12 and Mini/Panel 1.1.12; the parent Extension package candidate is 0.1.184. Verify each against its own source before future updates.
- Automation Controller 1.0.16 is a separate project and must never be used as the CDS version.
- Nexora Core 1.2.5 and Connector 0.1.43 remain LOCK; do not promote unrelated connector candidates or modify the locked baseline.

**Master-App baseline**
- Master-App GitHub \`main\` README remains R31.
- R33 is a reference-candidate patch found outside the current \`main\` checkout; it is not recorded as merged or production-approved.
- This context entry does not increment the Master-App release number or approve R32/R33 migration.

**CDS implementation snapshot**
- Latest inspected CDS \`main\` checkpoint: E35–E38 source integration, commit \`525721502edfa2521363813321a69d7edc30da15\`.
- E35/E36/E37 have isolated regression results recorded in the private project checkpoint; those results are not browser/production E2E certification.
- E38 export/verify source is integrated, but its current test fixture still uses an IndexedDB \`openCursor()\` mock while the source now calls \`getAll()\` / \`getAllKeys()\`. TypedArray bytes are not currently added to the size counter. E38 must remain REVIEW until those issues are fixed and its test runs.
- No actual local Master-App/CDS backup artifact has yet been created and verified.
- E34 provider DOM calibration and actual Chrome/native Extension QA remain open. GitHub Actions stays SKIP.

**Next action**
- Repair and run E38 tests; create and verify the actual local backup; run local preflight/integration/Extension QA; verify the live version matrix; append the next ledger entry and private project checkpoint. Preserve main-only, port 8164, existing ACC/HOLD/LOCK, and Nexora Core/Connector lock.

**Detailed implementation record:** stored in the authorized private project checkpoint; do not copy private source or local data into this public ledger.


**Private checkpoint cross-reference (2026-12-12):** The detailed CDS record for this entry is \`CTX-CDS-20261212-MASTER-001\`, committed to the authorized private CDS repository on \`main\` as \`e47dc5948b9e779830ee8d1a1b77d44fb93e1117\`. The public ledger intentionally contains no private source or runtime data.

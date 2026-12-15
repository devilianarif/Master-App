# Development workflow — REVIEW
Read target project instructions and ACC/HOLD before edits. Inventory, classify, select version-pinned optional modules, propose changes, implement only authorized scope, test, record exact evidence and rollback. No forced framework conversion, fake progress, blind secret copying, cross-project mutation, or branch creation in Master. Distinguish reference code from real runtime. Stop on conflicting decisions or missing permissions.


For reusable code, CSS, themes, components, prompts or automation, follow the reusable-asset-curation skill and the Master-App Reusable Asset Governance document. Keep source projects unchanged, preserve ACC/HOLD/LOCK, verify license and compatibility, and record exact QA scope.


## Mandatory release preflight and Learning & Lock
ChatGPT, Dot, coding and scheduled agents must read [release-regression-guard](release-regression-guard/SKILL.md) at the start of resumed implementation and before publishing changes. Apply its gates to every feature, UI adjustment, generated output, fix and update. Existing ACC/HOLD/LOCK remains authoritative. Do not report runtime PASS from source inspection or publish a known failing candidate. Record scoped evidence and follow up repeated failure classes with preventive regression tests.

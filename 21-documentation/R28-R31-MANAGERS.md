# R28–R31 — Integrated local reference

- R28 module manager resolves exact stable semantic versions, dependencies, conflicts and cycles. Non-ACC and app-local modules block adoption. Even a clear plan requires manual compatibility/security/license/rollback review. No file installation.
- R29 datasheet manager validates JSON rows against a declared field schema, finds duplicate string keys and reports bounded row/field errors without printing cell values. No live Sheets/Excel/SQL integration or writes.
- R30 optional Tkinter backup GUI calls the existing local backup engine. Confirm backup/restore, run in worker thread, show real result. Existing backup limits apply. Restore must specify a new folder, not an existing directory. Native UI execution pending.
- R31 dashboard links local registry, module/datasheet checks, backup GUI instructions, component lab and workspace/QA documentation. Browser does not execute Python or Git. Serve only on loopback from a reviewed public-safe checkout without private files, or use a controlled static file allowlist. Do not expose a full private workspace with a static HTTP server.

Run `node 18-testing-qa/r28-r31.test.mjs`. 20/20 assertions passed in isolated JS runtime before upload on the same function definitions; exported module/Node test and browser UI execution still pending. No private data copied or existing project migration. Native, browser, end-to-end, provider and full QA gates remain REVIEW/HOLD.

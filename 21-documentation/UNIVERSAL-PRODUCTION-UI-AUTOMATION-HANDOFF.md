# Universal production UI — locked workspace and automation separation
Status: reusable design decision / implementation review pending.
This is sanitized architectural learning, not a private project checkpoint or source archive.

- Separate single-item production workspace from reusable presets, workflow policy, and batch queue.
- Lock approved production UI before reviewing automation UI; changes remain incremental and regression-tested.
- Presets use the same stage names, field definitions, validation and defaults as production; avoid duplicate engine or stale copies of configuration.
- Store an immutable preset snapshot when launching a job. Existing projects must not change silently when presets are updated.
- Auto/Manual/Off controls use conditional disclosure. Reuse existing compatible assets before generating missing assets; preserve user decisions and explicit overrides.
- Preset testing creates an isolated test project. Queue handoff uses stable IDs, deduplication, idempotent commands and real job state; no simulated progress presented as production success.
- Keep compact sticky navigation, bounded preview, natural scroll and clear status transitions.
- Separate UI demo QA, persistence QA, engine runtime QA and release readiness. Preserve prior baseline and record a hash, rollback route, blockers and next action in private context.
- Keep private source, prompts, raw checkpoints and assets outside public repositories. Main-only incremental updates; no destructive refactor.

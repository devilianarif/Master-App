# Context, Memory and Conversation-History Architecture — REVIEW

Status: ACC / universal architecture; Master-App pilot authorized 2026-12-12. This document clarifies the existing Master-App checkpoint and memory rules. It does not replace project ACC/LOCK standards or authorize bulk migration. The approved pilot is limited to Master-App, its existing schema, documentation and reusable-library governance.

## 1. Purpose

Provide reliable low-memory continuity across chats, projects and AI sessions without losing decisions, evidence, history or recovery paths.

Keep five concerns separate:
1. **Conversation history:** what was discussed, when, for which project, and what changed.
2. **Active context:** the smallest accurate resume package needed to continue now.
3. **Checkpoint archive:** immutable, detailed topic/work-unit records with stable IDs.
4. **Canonical project artifacts:** actual source documents, code, data, assets and manuscripts.
5. **Backups/recovery:** independently restorable copies of the canonical artifacts and runtime state.

A checkpoint is not a transcript. A Git commit is not a database/media backup. ChatGPT Memory is not the durable project record.

## 2. Ownership and source-of-truth hierarchy

- **Master-App:** global project registry, shared governance, cross-project context index, conversation-history index and backup routing. It stores only summaries/pointers for other projects, not duplicate project lore, manuscripts, datasets or source code.
- **Master Game:** game-domain rules, game catalog, game-specific memory and workflow. Its official six tabs remain Main, Universal, Database, Alur Produksi, Script Unity and Memori.
- **Master Light Novel:** novel catalog, author authority, canon rules, novel-specific memory and workflow. Its official five tabs remain Main, Universal, Database, Alur Produksi and Memori.
- **Project sources:** the actual Game Doc/Game Data/Unity repository or the actual Novel Data/manuscript documents remain authoritative for their respective content.
- **GitHub:** code and versioned technical checkpoints in the appropriate project repository, using the existing main-only policy. If an app has no GitHub, Master-App may host a user-approved public archive under 24-backup/public-archives/ after exact content, ownership, license and security review. If an app already has its own GitHub, that repository remains canonical; Master-App stores an index/pointer unless a separate snapshot is explicitly requested. Private/restricted data stays in owner-only Drive or the authorized private repository.
- **Google Drive:** native Sheets/Docs, GDDs, manuscripts, project data and explicitly authorized private conversation archives. Use Sheets for indexes, metadata, status and links—not as a binary/source-code store. Actual files too large for cells belong in the appropriate GitHub archive or Drive folder.
- **Local/private storage:** IndexedDB, Firestore exports, local databases, generated media and runtime-specific state when GitHub or Drive cannot faithfully preserve them.
- **ChatGPT Memory:** a small supporting summary where available; never the sole source and never assumed to capture every chat automatically or in the background.

Resolve conflicts using verified current source plus the latest valid user decision. If source, permission, status or version conflicts, stop the affected write and mark HOLD until reconciled.

## 3. Three-layer memory model

### Layer A — Active Resume Card

Maintain one active card per entity, not one card for the entire account. It is a compact pointer, not a second project database.

Recommended fields:
- stable project/entity ID and name;
- active baseline/version and authoritative source links;
- current objective and current workstream;
- protected ACC/HOLD/LOCK and explicit scope limits;
- latest verified result and evidence reference;
- open risks/blockers;
- next action;
- latest checkpoint ID and capture/backup status.

Keep it concise (recommended target about 1,500–3,000 characters, not a hard truncation limit). If it grows, move unique detail to an archive record and replace it with a pointer. Never delete unique history to meet a character target.

### Layer B — Append-only Topic / Work-Unit Archive

Create a stable checkpoint ID for each substantive topic, decision set, milestone, audit, risky change or cross-session handoff. Example: \`CTX-GAME-ASHCOIL-20261212-001\`.

Record:
- project/entity, date and topic;
- conversation title and source link/ID when actually available;
- scope and user intent;
- discussion, alternatives, analysis and reasons;
- decisions, exact ACC/HOLD/LOCK and what they do/do not authorize;
- changed source artifacts, version, branch and commit;
- actual tests and evidence, including exact test scope;
- revisions, lessons and superseded decisions;
- backup artifact, checksum and restore status;
- unresolved risks and next action;
- predecessor/supersedes references.

Keep records append-only. Correct an error by adding a superseding record and evidence; do not erase the prior record. Split oversized content into numbered parts with a manifest and readback.

### Layer C — Canonical Artifacts

Store the actual content once in its proper source:
- code in the project repository;
- game design/story in the official Game Doc;
- game content, level, asset and implementation data in Game Data / Unity;
- novel prose in the official manuscript;
- canon, character/world facts, timeline, chapter breakdown and status in the official Novel Data;
- media/assets in their approved asset store.

Memory and checkpoint records link to these artifacts; they do not duplicate entire code files, datasets, assets or manuscript chapters.

## 4. Low-memory capture and resume

- Do not create a large archive record for a trivial acknowledgement or a repeated "continue" that adds no new decision, result or evidence.
- Capture every **substantive** turn as a compact delta in the current topic context: new user requirement, idea, alternative, criticism, decision, ACC/HOLD/LOCK, implementation, test, blocker, learning or next action.
- At a topic switch, major decision, milestone, before a risky write, before a handoff, or when context is getting long: freeze the topic into an append-only checkpoint and refresh the Active Resume Card.
- Maintain one current active card per entity; older topic details stay in the archive and are loaded only when relevant.
- On resume, load only: the relevant Active Resume Card, latest checkpoint, protected decisions, and the smallest source slices needed. Fetch older archive parts only when the task requires them.
- Recompile by deduplicating only proven-identical material, marking superseded decisions with reasons, and preserving unique evidence and original references.
- Do not compress by dropping context, decisions, user corrections, source provenance, unresolved issues or HOLD/LOCK constraints.

## 5. Conversation-history and privacy rule

Default chat capture is **context-only**, not verbatim transcript storage.

Store the conversation title, date, project/entity, topic summary, important user instructions, reasoning/alternatives, decisions, evidence, result and next action, plus a source link/ID only when it is genuinely available.

Full transcript, full message export, or raw chat archive is stored only after explicit user authorization and only in private authorized storage (for example a private Drive Doc). Never put full transcripts, personal data, credentials, private source or proprietary content in the public Master-App repository. The user's separate approval for public project archives does not authorize publication of chat history or restricted data.

If the conversation cannot be accessed or linked, mark the capture as PARTIAL/MISSING and state the limitation. Do not claim full history, automatic background capture, or guaranteed cross-account/chat access.

## 6. Existing Master schemas — preserve them

No new tab, column, or replacement schema is needed for this design.

- **Master-App Memori:** keep the existing A:M fields. Use M (Context Package) as the concise resume pointer; use existing Discussion, Analysis, Keputusan, Progres, Revisi, Checkpoint, Selanjutnya, Sumber and Tanggal fields for their current purpose.
- **Master Game Memori:** keep existing A:L fields and its per-game active/archive records. Use Context, Preferences, Discussion, Analysis, Keputusan, Progres, Revisi, Checkpoint, Selanjutnya, Sumber and Tanggal without moving or collapsing columns.
- **Master Light Novel Memori:** keep existing A:L work-level context and the existing N:S memory register. Preserve the register's category, status, memory/decision/evidence and source/link structure. Do not create duplicate story data or replace canon sources with a compressed memory cell.

One active record per entity; archive entries carry stable IDs. Do not force a single active record for all games or all novels.

## 7. Domain adapters

### Game

Master-App indexes the game project and points to Master Game. Master Game controls game-domain rules. For each game, keep the active context focused on:
- game identity/series, type, genre and target platform;
- approved design pillars, gameplay loop, story/canon source and scope;
- current production stage and next gate;
- content/level/asset/implementation status;
- engine/repository baseline, source commit and build target;
- QA evidence, blockers, rollback and next action.

Game Doc remains the design/story source; Game Data and Unity project remain the operational/implementation sources. Never promote a concept or mock test into a verified build result.

### Light Novel

Master-App indexes the work and points to Master Light Novel. Master Light Novel controls writing/canon rules. For each work, keep the active context focused on:
- work/IP identity, Original/Remake/Reboot continuity;
- author authority, language/voice/POV and scope;
- Saga/Arc/CH/SCH position and canonical source;
- ACC/HOLD/LOCK, canon certainty and editorial/production status;
- latest written chapter/part, verified word count and review state;
- open continuity issues and next authorized writing/review action.

The manuscript is authoritative for written events, dialogue and POV. Novel Data is authoritative for structured canon, timeline, character/world records, chapter plan and status. A planned chapter is not a written event. Never copy full prose into Memory or import another novel's lore.

## 8. Independent status dimensions

Do not collapse these into one status field:
- **Decision:** DISCUSSION / PROPOSAL / ACC / HOLD / LOCK / SUPERSEDED.
- **Implementation:** NOT STARTED / IN PROGRESS / IMPLEMENTED.
- **QA:** NOT RUN / PASS / FAIL / PARTIAL, always with exact scope and evidence.
- **Capture:** COMPLETE FOR SCOPE / PARTIAL / PENDING / MISSING / FAIL.
- **Backup:** NOT REQUIRED / PENDING / CREATED / VERIFIED / RESTORE TESTED.

An ACC decision does not mean implementation, QA, capture or backup is complete.

## 9. Backup and retention routing

- Do not create a new full backup for every chat turn. Chat history capture and artifact backup are different operations.
- Before a risky edit, migration, schema change, bulk update or destructive operation, use a current verified backup or create one first.
- Preserve the existing retention rule: default one verified current backup per primary file; two for elevated risk; maximum three unless a documented exception applies. Never rotate unique source, approved artifacts or unrecoverable evidence.
- Google Sheets/Docs: native Drive copy in the approved archive location; verify file ID, source ID, timestamp, content/structure and readback.
- Code: commit to the appropriate project GitHub \`main\`; verify commit SHA and file readback. No new branches, force push or public upload of private content.
- Runtime data: export from the actual runtime/database to authorized private storage; verify checksum and perform a restore/readability test. GitHub source history does not back up IndexedDB, local databases or generated media.
- Public Master-App GitHub: generic, sanitized policy/checkpoint index only. Detailed private project checkpoints stay in private project repositories or Drive.
- Keep the existing 3-2-1-1-0 policy risk-based; do not create redundant copies solely to satisfy a numeric target.

## 10. Operating sequence

1. Route the request to the exact project/entity; prevent cross-project context bleed.
2. Read the Active Resume Card, latest checkpoint, ACC/HOLD/LOCK and canonical source.
3. Capture the new substantive delta with source/provenance.
4. Work only inside the authorized scope; preserve source and history.
5. Test and report exact evidence and limitations.
6. Update the Active Resume Card and append the topic checkpoint when the work unit, decision or handoff warrants it.
7. Back up only the affected canonical artifacts when risk requires; verify the backup separately.
8. Update the Master-App index with a concise cross-project pointer; do not duplicate project-specific detail.
9. On the next chat, resume from the active card and latest checkpoint rather than reloading the entire history.

## 11. Reusable asset library

Reusable code, CSS, design tokens, themes, components, utilities, prompts, workflows, automation and agent skills are stored separately from application production code in the existing Master-App library structure. See [Reusable Asset and Skill Library Governance](REUSABLE-ASSET-AND-SKILL-LIBRARY-GOVERNANCE.md).

- 03-code-library: language-specific code and utilities.
- 05-design-system: neutral global CSS, design tokens, theme adapters and versioned theme references. Application identity and approved themes remain app-specific; global CSS must be namespaced and opt-in.
- 06-components: reusable UI/engine components grouped by platform and behavior.
- 12-asset-library: visual/media/font/icon assets with provenance and license records.
- 16-agent-skills: portable SKILL.md instructions that teach agents how to inspect, validate and reuse the library.

Only extract an asset after source provenance, license/permission, dependencies, security, compatibility and tests are checked. Preserve the original project source and ACC baseline. A library entry can be REVIEW, VERIFIED, ACC, HOLD or DEPRECATED; these states do not automatically change the source project's status. Learning from an asset is allowed; copying or integrating it into another project requires a compatibility review and the destination project's scope/approval. Never copy secrets, private data, user content or unlicensed third-party code. Master-App is public; it may contain only sanitized generic library references. Private project code stays in its authorized private repository or private Drive storage.

## 12. Rollout gate

The user approved the architecture and a limited Master-App pilot on 2026-12-12. The pre-pilot native Master-App backup is 1tK05coptMkWhkvO6g39MQOPCCecYJbO_YNngrYZFZg0; readback confirmed the inspected Memori and Universal ranges match. The approved Universal rule, active Memori context, backup register and library index/skill scaffolding are now recorded; a 10/10 structural resume-package check passed, while a real fresh-chat resume test remains pending. Pilot changes may update existing approved fields, append the approved universal rule and add library documentation/manifest/skill on main. Do not compact existing long memory cells, move rows, add tabs/columns, delete archive records, change retention, or migrate historical project code until a separate scoped review and backup are completed. Master Game and Master Light Novel remain unchanged until their own pilot is approved.

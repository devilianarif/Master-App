# Global UI — Minimal Startup Loading
User decision: 2026-12-09. Scope: universal startup presentation for applications that require startup/recovery loading. Approved visual pattern: one compact group centered in the viewport, no mock workspace or decorative loading panels. Existing approved app identity/theme and runtime contracts remain protected. Native/game technology adapts the same layout where applicable; no forced splash for an instantly ready app.

## Layout contract
1. Existing app logo or icon, approximately 32–48px.
2. App name, readable semibold, approximately 15–18px.
3. Canonical numeric version only, approximately 12px.
4. Thin horizontal progress line, approximately 140–180px wide and 2–4px high.
5. Current stage (optional number when actual sequence exists), one line, approximately 11–12px.
6. Brief real status, approximately 12–14px. Show recovery detail and an appropriate retry action only on delay/error/blocked states.

Flat theme background; no header, sidebar, dashboard mock, fake player/waveform, large card, duplicated status, percentage without measurement, or decorative delay. Use existing semantic tokens, not one forced palette. Keep group centered on desktop and mobile; wrap long status/error text, preserve readable font sizes and accessible contrast. Respect reduced motion. Do not hide actionable failure behind a spinner.

## Runtime contract
Use actual startup stages, readiness and recovery signals. Progress is determinate only when meaningful measured completion is available; otherwise use indeterminate animation or static indicator with reduced motion. Reveal the actual app when ready; no fixed minimum splash duration or artificial delay. Separate startup readiness from optional network/AI services; do not force login again or block offline-ready local workspace unnecessarily. Keep prior recovery/checkpoint behavior and data protection. Retry only when safe; never auto-delete storage, reset credentials, duplicate active requests or claim success on timeout. Use status live region and accessible progress semantics; avoid repeatedly announcing unchanged text. Prevent interaction with hidden underlying UI using the target framework's actual focus/inert strategy. Restore focus after readiness as appropriate.

## Reference CSS
[loading.css](global-css/loading.css) is a scoped, optional visual implementation. Map its tokens to the app theme and use the existing runtime controller. CSS does not implement readiness, focus management or progress measurement. Example structure: .master-loading > .master-loading__group with logo, title, version, progress track, stage, status and optional error/retry. Set data-progress="known" only for a measured value; set --loading-progress on the track to its measured percentage. Set data-state="blocked" or "error" to stop animation. A real native progress element or equivalent accessible ARIA role must be supplied by the adopter; never include aria-valuenow for unknown progress.

## Adoption and evidence
Apply to new loading UI and explicitly authorized revisions. Do not migrate all existing apps or replace other ACC screens automatically. Design standard recorded; reference CSS has not been visually tested in a browser. Per-app checks: readiness reveal, slow startup, recovery, safe retry, offline, keyboard/focus, mobile/desktop, theme, reduced motion and actual progress. Keep QA status separate from design approval and numeric version names.

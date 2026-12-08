# Governance — REVIEW
Existing ACC/LOCK decisions remain authoritative. Migration and production release HOLD remain effective. MAIN ONLY for Master development; legacy branch names are observed, not changed.
- Inventory repositories read-only. No automatic clone, migration or forced cross-app updates.
- Promote shared code only after provenance, license, security, dependency and regression review.
- Keep private source, actual datasets, credentials, proprietary assets and project registry out of public repositories.
- Maintain one canonical implementation per module; pin version and source commit.
- Shared modules are optional; no mandatory AI runtime for games or offline tools.
- No destructive Git operations or unapproved cross-project writes.

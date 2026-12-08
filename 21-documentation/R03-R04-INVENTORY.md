# R03–R04 — Inventory and extraction protocol

Run `python 14-automation/source_inventory.py --repo PATH` against each existing local repository root. Run `python 14-automation/source_inventory.py --self-test` for five fixture checks. Counts cover unique tracked index paths, not source contents or remote freshness. Exclusion rules are heuristics; review excluded legacy versions, vendor paths and nested Unity projects individually. No clone or writes to target repositories.

## Evidence and project mapping
Record project alias, observed branch, manifest path/blob, runtime/engine version, source roots, local components, shared candidates, data aliases, ACC/HOLD and audit state in a private local registry. Distinguish package version from product release. Prefer actual manifests to historical README; discrepancies require REVIEW. A missing root marker is not proof of absent technology: Unity and extension projects may be nested. Never publish private registry, source or datasets in this public scaffold.

## Promotion gates
1. Inventory candidate source and canonical owner; pin source commit and file hash.
2. Check existing ACC, local behavior, data isolation, secrets, dependencies, provenance and license.
3. Choose universal contract, engine adapter, feature pack or app-local implementation. Keep the original intact.
4. Reuse existing approved module where possible; avoid duplicate canonical implementation.
5. Test isolated fixture plus actual target runtime, compatibility, regression and rollback.
6. Review and explicit ACC for adoption. No automatic migration or production release.

Public scaffold status: REVIEW. Private project audit evidence and source extraction remain local until repository visibility is private and permissions are verified.

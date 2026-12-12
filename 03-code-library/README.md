# Reusable Code Library

Status: governed by the ACC Reusable Asset and Skill Library policy.

This directory stores small, reusable code units and reference implementations. Keep canonical application source in its original project repository. Do not use this library as a dump of whole applications.

## Structure

- css/ — scoped styles and CSS helpers.
- html/ — minimal, dependency-documented examples.
- javascript/ — portable JS utilities.
- typescript/ — typed contracts and helpers.
- csharp/, java/ — engine/platform-specific code.
- catalog.json — index of reusable assets across code, design and component directories.

## Current entries

See catalog.json. Initial files are REVIEW references only; static inspection is not a test pass.

## Contribution gate

Inspect source and commit, license/permission, dependencies, security and data handling. Extract the smallest useful unit without moving or overwriting the source. Add reproducible tests and an example, record the exact QA scope, then update the catalog. Use UNSPECIFIED / NO LICENSE GRANT when license or ownership cannot be established. This Master-App repository is PUBLIC and has no repository-wide license; public visibility is not permission to redistribute. Keep only sanitized generic references here. Private/proprietary code from APS, Nexora, Story Writer or other apps must stay in its authorized private source repository or private Drive storage. No secret, token, private dataset or raw chat transcript belongs here.

## Reuse

Check the destination project's framework, theme, ACC/HOLD/LOCK, dependencies and version first. Adapt through a wrapper or adapter. Integrate only the needed unit, run destination-specific tests and document rollback. Source verification does not imply destination integration or QA.

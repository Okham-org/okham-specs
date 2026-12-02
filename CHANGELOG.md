# Changelog

## Repository layout (2026-12-02)

- Group the 0.1.0 specifications, schemas and examples under [archive/0.1.0/](archive/0.1.0/). The three active directories contain the eight current families.

## 0.2.0-rc.1 (2026-12-02)

- Prepare eight current-source schema/specification editions with exact provenance.
- Keep the active candidate separate from preserved historical registries and versioned files.
- Retain working string ruleset references in OVR; require the OFR envelope expected by consumers.
- Add migration guidance and focused checks. Existing consumers retain their pinned versions.

## v0.1.2 (2026-02-06)

- Add **OAP** (OKHAM Application Package) manifest schema `schemas/oap/0.1.0/schema.json`.

## v0.1.1 (2026-02-06)

- BREAKING: Rename schema manifests from `contract.json` to `manifest.json`.
- Add Apache-2.0 `NOTICE`.

## v0.1.0

Initial public snapshot of OKHAM specifications and schemas.

- Canonical OKHAM contracts (specs + JSON Schemas)
- Registries for discovery (`registry/`)
- Supporting materials (examples/docs where present)

# OTC — Open Type Contract

- Specification/schema edition: 0.2.0
- Status: draft in release candidate 0.2.0-rc.1
- Prepared: 2026-11-22
- Schema: [schema.json](../../../schemas/otc/0.2.0/schema.json)
- Current example: [current.json](../../../examples/otc/0.2.0/current.json)

## Purpose

Describe structured types, fields and constraints shared by project records and operations.

## Source and conformance

This edition is derived from the currently selected OKHAM validation resources and concrete examples, identified in [source-selection.json](../../../release/source-selection.json). Historical GitHub text is not assumed correct when it disagrees with those sources.

The linked JSON Schema defines structural admission. The implementation notes below delimit semantic validation and execution. A schema pass alone is not a claim of full behavioral conformance. Historical 0.1.0 sources remain unchanged.

## Document fields

| Field | Presence | Meaning |
|---|---|---|
| `abstract` | Optional | If true, type cannot be instantiated directly |
| `deprecated` | Optional | If true, type is deprecated |
| `deprecatedReason` | Optional | Reason for deprecation |
| `description` | Required | Purpose description of the type |
| `examples` | Optional | Example values |
| `extends` | Optional | Parent type ID to inherit from |
| `fields` | Required | Field definitions |
| `id` | Required | Unique namespaced type identifier |
| `implementations` | Optional | Language-specific bindings |
| `metadata` | Optional | Additional metadata |
| `mixins` | Optional | Mixin type IDs for composition |
| `name` | Required | Human-readable type name |
| `otc` | Required | OTC specification version |
| `schema` | Optional | JSON Schema representation |
| `status` | Optional | Stability status |
| `tags` | Optional | Classification tags |
| `version` | Optional | Type version (semver) |

Nested requirements, patterns, enums and extension points are defined by the schema, including its `$defs`. Additional properties are admitted only where that schema permits them.

## Semantics and implementation boundaries

The selected current schema uses qualified global identities. Field names are local to the type. An instance referencing a type is a separate artifact: validating a type definition does not validate an arbitrary instance of that type. Resolve the exact referenced type and use its instance validation rules. UI, privacy and accessibility hints do not themselves enforce application behavior.

## Versions and existing artifacts

The schema edition is 0.2.0. An artifact's own version, and any embedded legacy wire marker such as `ovr`, `otc`, `component`, `policy` or `ofr.version`, are separate values. This edition preserves the marker constraints used by current validators; it does not silently relabel existing artifacts. The supplied current examples therefore retain their original markers. A producer must document which schema edition and content hash it validated against; an embedded 0.1.0 marker alone cannot distinguish the historical divergent schemas.

See [migration](../../../release/MIGRATION.md) for source differences and consumer boundaries. This draft has no publication timestamp or stable designation.

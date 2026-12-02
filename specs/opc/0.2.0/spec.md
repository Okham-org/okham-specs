# OPC — Open Policy Contract

- Specification/schema edition: 0.2.0
- Status: draft in release candidate 0.2.0-rc.1
- Prepared: 2026-11-22
- Schema: [schema.json](../../../schemas/opc/0.2.0/schema.json)
- Current example: [current.json](../../../examples/opc/0.2.0/current.json)

## Purpose

Describe the conditions and decisions that govern an operation.

## Source and conformance

This edition is derived from the currently selected OKHAM validation resources and concrete examples, identified in [source-selection.json](../../../release/source-selection.json). Historical GitHub text is not assumed correct when it disagrees with those sources.

The linked JSON Schema defines structural admission. The implementation notes below delimit semantic validation and execution. A schema pass alone is not a claim of full behavioral conformance. Historical 0.1.0 sources remain unchanged.

## Document fields

| Field | Presence | Meaning |
|---|---|---|
| `condition` | Required | See linked schema for shape and constraints. |
| `decision` | Required | See linked schema for shape and constraints. |
| `id` | Required | Policy identifier (unique, namespaced). |
| `metadata` | Optional | See linked schema for shape and constraints. |
| `name` | Required | Human-readable policy name. |
| `policy` | Required | OPC version (semantic version). |
| `scope` | Required | Policy scope. |
| `status` | Required | Lifecycle status. |
| `target` | Optional | See linked schema for shape and constraints. |
| `version` | Required | Policy version. |

Nested requirements, patterns, enums and extension points are defined by the schema, including its `$defs`. Additional properties are admitted only where that schema permits them.

## Semantics and implementation boundaries

A policy declaration is not an enforcement engine. The chosen host must interpret its expression language and apply its decision using actual context and permissions. Structural validity does not establish that CEL or another expression has executed. A policy record cannot grant the agent additional host permissions. Authoring guidance and runtime enforcement must be identified separately.

## Versions and existing artifacts

The schema edition is 0.2.0. An artifact's own version, and any embedded legacy wire marker such as `ovr`, `otc`, `component`, `policy` or `ofr.version`, are separate values. This edition preserves the marker constraints used by current validators; it does not silently relabel existing artifacts. The supplied current examples therefore retain their original markers. A producer must document which schema edition and content hash it validated against; an embedded 0.1.0 marker alone cannot distinguish the historical divergent schemas.

See [migration](../../../release/MIGRATION.md) for source differences and consumer boundaries. This draft has no publication timestamp or stable designation.

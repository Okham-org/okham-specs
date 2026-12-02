# OLR — Open Linting Ruleset

- Specification/schema edition: 0.2.0
- Status: draft in release candidate 0.2.0-rc.1
- Prepared: 2026-11-22
- Schema: [schema.json](../../../schemas/olr/0.2.0/schema.json)
- Current example: [current.json](../../../examples/olr/0.2.0/current.json)

## Purpose

Describe portable linting rules in the profile admitted by the current OKHAM catalogue runner.

## Source and conformance

This edition is derived from the currently selected OKHAM validation resources and concrete examples, identified in [source-selection.json](../../../release/source-selection.json). Historical GitHub text is not assumed correct when it disagrees with those sources.

The linked JSON Schema defines structural admission. The implementation notes below delimit semantic validation and execution. A schema pass alone is not a claim of full behavioral conformance. Historical 0.1.0 sources remain unchanged.

## Document fields

| Field | Presence | Meaning |
|---|---|---|
| `rulesetId` | Required | See linked schema for shape and constraints. |
| `version` | Required | See linked schema for shape and constraints. |
| `description` | Optional | See linked schema for shape and constraints. |
| `metadata` | Required | See linked schema for shape and constraints. |
| `rules` | Required | See linked schema for shape and constraints. |

Nested requirements, patterns, enums and extension points are defined by the schema, including its `$defs`. Additional properties are admitted only where that schema permits them.

## Semantics and implementation boundaries

This is the current catalogue-rules profile, not a promise to support every assertion from earlier drafts. `metadata.namespace`, rule identifiers, selectors and assertion parameters follow the linked schema. Each runner must state which assertion names it implements and what they check. Schema validation cannot evaluate assertions or resolve all references. OAS and OCS from the historical collection are not implicit dependencies of this edition. Rules and reports remain useful without an OBC execution engine.

## Versions and existing artifacts

The schema edition is 0.2.0. An artifact's own version, and any embedded legacy wire marker such as `ovr`, `otc`, `component`, `policy` or `ofr.version`, are separate values. This edition preserves the marker constraints used by current validators; it does not silently relabel existing artifacts. The supplied current examples therefore retain their original markers. A producer must document which schema edition and content hash it validated against; an embedded 0.1.0 marker alone cannot distinguish the historical divergent schemas.

See [migration](../../../release/MIGRATION.md) for source differences and consumer boundaries. This draft has no publication timestamp or stable designation.

# OSR — Open Snippet Registry

- Specification/schema edition: 0.2.0
- Status: draft in release candidate 0.2.0-rc.1
- Prepared: 2026-11-22
- Schema: [schema.json](../../../schemas/osr/0.2.0/schema.json)
- Current example: [current.json](../../../examples/osr/0.2.0/current.json)

## Purpose

Describe reusable snippets with explicit execution profiles, platform requirements and verification evidence.

## Source and conformance

This edition is derived from the currently selected OKHAM validation resources and concrete examples, identified in [source-selection.json](../../../release/source-selection.json). Historical GitHub text is not assumed correct when it disagrees with those sources.

The linked JSON Schema defines structural admission. The implementation notes below delimit semantic validation and execution. A schema pass alone is not a claim of full behavioral conformance. Historical 0.1.0 sources remain unchanged.

## Document fields

| Field | Presence | Meaning |
|---|---|---|
| `description` | Required | See linked schema for shape and constraints. |
| `id` | Required | See linked schema for shape and constraints. |
| `metadata` | Optional | See linked schema for shape and constraints. |
| `name` | Required | See linked schema for shape and constraints. |
| `osr` | Required | See linked schema for shape and constraints. |
| `snippets` | Required | See linked schema for shape and constraints. |

Nested requirements, patterns, enums and extension points are defined by the schema, including its `$defs`. Additional properties are admitted only where that schema permits them.

## Semantics and implementation boundaries

Every snippet requires its execution profile in this current application-package shape. The profile records language, mode, runtime, operating systems, platforms, architectures, requirements, evidence and verification. These are declarations, not permission to execute code and not proof of successful verification. A consumer must check requirements and evidence for the requested environment. A snippet is implementation material; an OFR operation describes the callable contract. The current application-package validator, rather than the older permissive memory-side OSR copy, is the selected source.

## Versions and existing artifacts

The schema edition is 0.2.0. An artifact's own version, and any embedded legacy wire marker such as `ovr`, `otc`, `component`, `policy` or `ofr.version`, are separate values. This edition preserves the marker constraints used by current validators; it does not silently relabel existing artifacts. The supplied current examples therefore retain their original markers. A producer must document which schema edition and content hash it validated against; an embedded 0.1.0 marker alone cannot distinguish the historical divergent schemas.

See [migration](../../../release/MIGRATION.md) for source differences and consumer boundaries. This draft has no publication timestamp or stable designation.

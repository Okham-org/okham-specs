# OUCC — Open UI Component Contract

- Specification/schema edition: 0.2.0
- Status: draft in release candidate 0.2.0-rc.1
- Prepared: 2026-11-22
- Schema: [schema.json](../../../schemas/oucc/0.2.0/schema.json)
- Current example: [current.json](../../../examples/oucc/0.2.0/current.json)

## Purpose

Describe UI components independently of a particular renderer, with implementation profiles and declared properties and events.

## Source and conformance

This edition is derived from the currently selected OKHAM validation resources and concrete examples, identified in [source-selection.json](../../../release/source-selection.json). Historical GitHub text is not assumed correct when it disagrees with those sources.

The linked JSON Schema defines structural admission. The implementation notes below delimit semantic validation and execution. A schema pass alone is not a claim of full behavioral conformance. Historical 0.1.0 sources remain unchanged.

## Document fields

| Field | Presence | Meaning |
|---|---|---|
| `component` | Required | OUCC schema version |
| `id` | Required | Unique component ID |
| `name` | Required | Human-readable name |
| `version` | Required | Component semantic version |
| `description` | Optional | Component description |
| `status` | Optional | Lifecycle status |
| `category` | Optional | Component category |
| `tags` | Optional | See linked schema for shape and constraints. |
| `props` | Optional | Component properties |
| `slots` | Optional | Component slots |
| `events` | Optional | Component events |
| `profiles` | Optional | Rendering profiles |
| `i18n` | Optional | Internationalization metadata |
| `a11y` | Optional | Accessibility metadata |

Nested requirements, patterns, enums and extension points are defined by the schema, including its `$defs`. Additional properties are admitted only where that schema permits them.

## Semantics and implementation boundaries

A declaration describes a component; rendering also requires an available implementation compatible with the declared profile. The current UI catalogue uses component-local identifiers, which are preserved by the selected schema. Do not silently replace them with the stricter global-identity context variant. Artifact hashes identify implementations but do not prove accessibility or behavior. Two kits are equivalent for a use only when the required properties, events, state and accessibility behavior are preserved and verified. Source and precompiled implementations are both possible where a renderer supports their profiles.

## Versions and existing artifacts

The schema edition is 0.2.0. An artifact's own version, and any embedded legacy wire marker such as `ovr`, `otc`, `component`, `policy` or `ofr.version`, are separate values. This edition preserves the marker constraints used by current validators; it does not silently relabel existing artifacts. The supplied current examples therefore retain their original markers. A producer must document which schema edition and content hash it validated against; an embedded 0.1.0 marker alone cannot distinguish the historical divergent schemas.

See [migration](../../../release/MIGRATION.md) for source differences and consumer boundaries. This draft has no publication timestamp or stable designation.

# OBC — Open Business Contract

- Specification/schema edition: 0.2.0
- Status: draft in release candidate 0.2.0-rc.1
- Prepared: 2026-11-22
- Schema: [schema.json](../../../schemas/obc/0.2.0/schema.json)
- Current example: [current.json](../../../examples/obc/0.2.0/current.json)

## Purpose

Describe ordered or branching behavior through named steps and transitions.

## Source and conformance

This edition is derived from the currently selected OKHAM validation resources and concrete examples, identified in [source-selection.json](../../../release/source-selection.json). Historical GitHub text is not assumed correct when it disagrees with those sources.

The linked JSON Schema defines structural admission. The implementation notes below delimit semantic validation and execution. A schema pass alone is not a claim of full behavioral conformance. Historical 0.1.0 sources remain unchanged.

## Document fields

| Field | Presence | Meaning |
|---|---|---|
| `description` | Required | Purpose description. |
| `id` | Required | Unique flow identifier. |
| `inputs` | Optional | Typed input parameters (OTC references). |
| `metadata` | Optional | Additional metadata. |
| `name` | Required | Human-readable flow name. |
| `outputs` | Optional | Typed output values (OTC references). |
| `policies` | Optional | Governance policies (OPC references). |
| `state` | Optional | Business state tracked during execution. |
| `steps` | Required | Flow steps. |
| `version` | Optional | Flow version (semver). |

Nested requirements, patterns, enums and extension points are defined by the schema, including its `$defs`. Additional properties are admitted only where that schema permits them.

## Semantics and implementation boundaries

Step identifiers are local; flow and referenced type identifiers are global. An implementation must resolve transitions, policy references and bound operations before claiming executable behavior. The schema alone does not prove that transitions reach existing steps or that an operation can run. The runtime catalogue is the basis here; Memory has a more permissive legacy-identity admission profile, which is not silently substituted for this public schema. No scheduler or state machine is required merely to read an OBC.

## Versions and existing artifacts

The schema edition is 0.2.0. An artifact's own version, and any embedded legacy wire marker such as `ovr`, `otc`, `component`, `policy` or `ofr.version`, are separate values. This edition preserves the marker constraints used by current validators; it does not silently relabel existing artifacts. The supplied current examples therefore retain their original markers. A producer must document which schema edition and content hash it validated against; an embedded 0.1.0 marker alone cannot distinguish the historical divergent schemas.

See [migration](../../../release/MIGRATION.md) for source differences and consumer boundaries. This draft has no publication timestamp or stable designation.

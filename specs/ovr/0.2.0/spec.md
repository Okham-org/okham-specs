# OVR — Open Validation Report

- Specification/schema edition: 0.2.0
- Status: draft in release candidate 0.2.0-rc.1
- Prepared: 2026-11-22
- Schema: [schema.json](../../../schemas/ovr/0.2.0/schema.json)
- Current example: [current.json](../../../examples/ovr/0.2.0/current.json)

## Purpose

Carry validation findings and their summary independently of the workflow or application that produced them.

## Source and conformance

This edition is derived from the currently selected OKHAM validation resources and concrete examples, identified in [source-selection.json](../../../release/source-selection.json). Historical GitHub text is not assumed correct when it disagrees with those sources.

The linked JSON Schema defines structural admission. The implementation notes below delimit semantic validation and execution. A schema pass alone is not a claim of full behavioral conformance. Historical 0.1.0 sources remain unchanged.

## Document fields

| Field | Presence | Meaning |
|---|---|---|
| `ovr` | Required | OVR version string (SemVer). |
| `run` | Required | See linked schema for shape and constraints. |
| `summary` | Required | See linked schema for shape and constraints. |
| `issues` | Required | See linked schema for shape and constraints. |
| `metadata` | Optional | See linked schema for shape and constraints. |

Nested requirements, patterns, enums and extension points are defined by the schema, including its `$defs`. Additional properties are admitted only where that schema permits them.

## Semantics and implementation boundaries

`run.rulesets` is a nonempty array of string identifiers, as used by the current producer, schema and report store. An identifier is not proof of an exact ruleset revision. Do not invent a revision or convert old reports to object references.

`summary.errors`, `summary.warnings` and `summary.infos` must count the corresponding `error`, `warn` and `info` entries in the actual `issues` array. JSON Schema cannot enforce this aggregate equality; a semantic check is required. When a report contains one page of findings, its summary describes that page. The current Memory profile stores whole-result counts separately in `metadata.totalSummary` and declares pagination; these are profile metadata, not mandatory fields for every OVR consumer.

A `runId` identifies the report's run or deterministic evaluation identity. A timestamp must be interpreted according to the producer's stated basis. The current Memory linter uses a deterministic input/result digest and the target record's update time, not a new wall-clock execution time. Do not describe that as a newly executed test.

The current report store also checks nonempty identifiers, safe relative issue paths, issue locations, and immutable content for a reused runId. These are storage-profile checks beyond the schema. Test counts, skipped checks and execution exit status remain separate from issue counts. No errors in a report is not proof that an application works or that checks actually ran.

## Versions and existing artifacts

The schema edition is 0.2.0. An artifact's own version, and any embedded legacy wire marker such as `ovr`, `otc`, `component`, `policy` or `ofr.version`, are separate values. This edition preserves the marker constraints used by current validators; it does not silently relabel existing artifacts. The supplied current examples therefore retain their original markers. A producer must document which schema edition and content hash it validated against; an embedded 0.1.0 marker alone cannot distinguish the historical divergent schemas.

See [migration](../../../release/MIGRATION.md) for source differences and consumer boundaries. This draft has no publication timestamp or stable designation.

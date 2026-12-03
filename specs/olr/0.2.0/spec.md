# OLR · Open Linting Ruleset

An OLR groups the checks a team wants to apply to its work. Each rule selects the documents to inspect, identifies a check the runner can perform, and gives the reader a useful message when a document fails.

## How a rule is read

| Where | Required fields | Meaning |
|---|---|---|
| Ruleset | `rulesetId`, `version`, `metadata`, `rules` | Identify the set and its version. `metadata.namespace` is required and starts with `okham.`. Include at least one rule. An optional `description` explains what the set covers. |
| Rule identity | `ruleId`, `severity`, `scope` | Identify the rule, classify its findings as `error`, `warn` or `info`, and name the area being checked. |
| Selection | `selector` | Requires `documentKind` and `globs`. Name the kind of document and give at least one filename pattern. |
| Evaluation | `assert`, `params` | Name the assertion implemented by the runner and supply its parameters as an object. |
| Finding | `message` | Explain the failed condition. The optional `suggestedFix` can tell the reader how to correct it. |

## From a rule to a finding

The published Memory rule selects documents of kind `note` under `note/*.json`. Its assertion is `memory.field_validation`, with `params.check` set to `FIELD-TYPE`. A runner implementing that assertion checks whether the stored value satisfies its resolved field contract. A mismatch produces an error with the rule's message.

The OLR records what to check. An [OVR](../../ovr/0.2.0/spec.md) records the findings of a particular run. Validating the OLR checks its structure. Applying it also requires a runner that understands its assertion and parameters.

Edition 0.2.0 · [JSON Schema](../../../schemas/olr/0.2.0/schema.json) · [Full example](../../../examples/olr/0.2.0/current.json) · [Castellano](spec.es.md)

# OVR · Open Validation Report

An OVR answers three questions about a check. What did the tool examine? Which rules did it use? What did it find? Keep the report together with the artifact or revision that was checked so another reader can interpret the result.

## Contents of a report

| Part | Required fields | Meaning |
|---|---|---|
| Document | `ovr`, `run`, `summary`, `issues` | Format marker, run description, finding counts and the list of findings. An empty `issues` list is valid. An optional `metadata` object can record more about the run. |
| `run` | `runId`, `timestamp`, `tool`, `rulesets`, `target` | Identify the run, give its date and time, name the tool, list at least one ruleset identifier as a string, and identify the target. An optional `baseline` names a comparison point. |
| `summary` | `errors`, `warnings`, `infos` | Three nonnegative integers. Each must count the corresponding `error`, `warn` or `info` entries in this report's `issues`. Check that equality separately from JSON Schema validation. |
| Each issue | `ruleId`, `severity`, `message`, `file`, `jsonPointer`, `evidence` | Identify the rule, classify and explain the finding, locate it in the document and provide the evidence. `evidence` can carry any JSON value. |

An issue may add a `line` or `column` (numbered from one), a `suggestedFix` and a `source`. A ruleset identifier alone may omit its exact revision. Record the version or hash separately when reproducibility depends on it. The Memory store additionally checks safe relative file paths and rejects different content submitted under an existing run identifier.

## Interpreting zero findings

The example has an empty list and three zero counts. Its metadata also records `tests: 3` and `skipped: 1`. A reader can see that the report contains no findings and that one test was skipped. The counts measure different things.

In a paged report the summary counts the findings on that page. Memory can record totals in `metadata.totalSummary`. It can also derive a run identifier from the evaluation inputs and result, and use the target's update time. Consult the producer's timestamp convention before treating such a report as evidence of a fresh run.

Edition 0.2.0 · [JSON Schema](../../../schemas/ovr/0.2.0/schema.json) · [Full example](../../../examples/ovr/0.2.0/current.json) · [Castellano](spec.es.md)

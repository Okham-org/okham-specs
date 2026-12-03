# OLR · Open Linting Ruleset

An OLR groups the checks a team wants to apply to its work. Each rule selects the documents to inspect, identifies a check the runner can perform, and gives the reader a useful message when a document fails.

## Field reference

Read each table within its named object. A required field must be present whenever that object is supplied. Brackets (`[]`) denote one array entry.

### Document

Only the fields listed here are accepted.

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `rulesetId` | string | Yes | Stable catalogue identifier for this collection of checks. Use at least four dot-separated segments. Each starts with a lowercase letter and continues with lowercase letters or digits. |
| `version` | string | Yes | Revision of the ruleset a runner should apply. Use three numeric parts, optionally followed by a suffix starting with `-` or `+`. |
| `metadata` | object | Yes | Information about the publisher and its namespace. |
| `rules` | array of objects | Yes | Checks to apply to the selected documents. At least one entry is required. |
| `description` | string | No | What this collection checks. |

### `metadata`

Additional properties are accepted.

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `namespace` | string | Yes | Namespace that owns the ruleset. Start with `okham.` and add one or more dot-separated segments beginning with a lowercase letter and continuing with lowercase letters or digits. |

### `rules[]`

Only the fields listed here are accepted.

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `ruleId` | string | Yes | Stable identifier used to connect a finding to its rule. Use at least four dot-separated segments. Each begins with a lowercase letter and may also contain digits, underscores or hyphens. |
| `severity` | string | Yes | How the runner classifies a violation. Allowed values are `error`, `warn`, `info`. |
| `scope` | string | Yes | Area of the project or contract covered by the rule. Must be nonempty. |
| `selector` | object | Yes | Selects the documents to inspect. |
| `assert` | string | Yes | Name of the assertion implemented by the runner. Must be nonempty. |
| `params` | object | Yes | Arguments passed to that assertion. |
| `message` | string | Yes | Explanation recorded when the assertion fails. Must be nonempty. |
| `suggestedFix` | string | No | Advice for correcting a violation. |

### `rules[].selector`

Additional properties are accepted.

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `documentKind` | string | Yes | Document kind recognised by the runner, for example `note`. Must be nonempty. |
| `globs` | array of strings | Yes | Filename patterns used to find the documents. At least one entry is required. Each entry must be nonempty. |

## From a rule to a finding

The published Memory rule selects documents of kind `note` under `note/*.json`. Its assertion is `memory.field_validation`, with `params.check` set to `FIELD-TYPE`. A runner implementing that assertion checks whether the stored value satisfies its resolved field contract. A mismatch produces an error with the rule's message.

The OLR records what to check. An [OVR](../../ovr/0.2.0/spec.md) records the findings of a particular run. Validating the OLR checks its structure. Applying it also requires a runner that understands its assertion and parameters.

Edition 0.2.0 · [JSON Schema](../../../schemas/olr/0.2.0/schema.json) · [Full example](../../../examples/olr/0.2.0/current.json)

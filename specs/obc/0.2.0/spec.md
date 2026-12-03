# OBC · Open Business Contract

An OBC describes how work moves from one step to the next. In the Memory save workflow, a classification step sends an ordinary record to one preparation step and a test suite to another. Both paths lead to authorization before storage.

## Field reference

Read each table within its named object. A required field must be present whenever that object is supplied. Brackets (`[]`) denote one array entry.

### Document

Only the fields listed here are accepted.

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `id` | string | Yes | Unique flow identifier. Use at least four dot-separated segments. Each starts with a lowercase letter and continues with lowercase letters or digits. |
| `name` | string | Yes | Human-readable flow name. Must be nonempty. |
| `description` | string | Yes | Purpose description. Must be nonempty. |
| `steps` | array of objects | Yes | Flow steps. At least one entry is required. |
| `inputs` | array of objects | No | Typed input parameters (OTC references). |
| `metadata` | object | No | Additional metadata. |
| `outputs` | array of objects | No | Typed output values (OTC references). |
| `policies` | array of strings | No | Governance policies (OPC references). |
| `state` | object | No | Business state tracked during execution. |
| `version` | string | No | Flow version (semver). Use three dot-separated numbers. |

### `steps[]`

Only the fields listed here are accepted.

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `id` | string | Yes | Unique step identifier within flow. Start with a lowercase letter, followed by lowercase letters, digits, underscores or hyphens. |
| `type` | string | Yes | Step type. Allowed values are `action`, `decision`, `subflow`, `event`. |
| `description` | string | Yes | Step purpose. Must be nonempty. |
| `action` | object | No | Configuration interpreted by the executor for an action step. |
| `events` | array of strings | No | Identifiers of events emitted by this step. |
| `inputs` | object | No | Step input mapping. |
| `outputs` | object | No | Step output mapping. |
| `policies` | array of strings | No | Policies applied to this step (OPC references). |
| `retry` | object | No | Retry configuration. |
| `timeout` | string | No | Maximum step duration (ISO 8601 duration). Use an ISO 8601 duration, such as `PT30S`. |
| `transitions` | array of objects | No | Outgoing transitions. Each is an open object interpreted by the executor. |

### `steps[].retry`

Additional properties are accepted.

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `backoff` | string | No | Backoff strategy. Allowed values are `fixed`, `exponential`, `linear`. |
| `delay` | string | No | Initial delay (ISO 8601 duration). Use an ISO 8601 duration, such as `PT30S`. |
| `maxAttempts` | integer | No | Maximum retry attempts. Minimum: 1. |

### `inputs[]`, `outputs[]`

Only the fields listed here are accepted.

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `name` | string | Yes | Parameter name. Start with a lowercase letter, followed by letters or digits. |
| `type` | string | Yes | OTC type reference. Use at least four dot-separated segments. Each starts with a lowercase letter and continues with lowercase letters or digits. |
| `default` | any JSON value | No | Default value if not provided. |
| `description` | string | No | Parameter description. |
| `required` | boolean | No | Whether parameter is required. Schema default: `true`. |

### `state`

Additional properties are accepted.

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `type` | string | Yes | OTC type reference for state structure. Use at least four dot-separated segments. Each starts with a lowercase letter and continues with lowercase letters or digits. |
| `initial` | object | No | Initial state values. |

## Defining the workflow

At workflow level, `inputs` and `outputs` are lists of parameters. Within a step, those names refer to objects that map values into and out of the step. The flow and its steps can each list policy references in `policies`. Workflow `metadata` can carry additional context.

## Following a branch

In the example, the step `classify` names an OFR operation in `action.operation`. Its `transitions` use `to` for the next step and `condition` for the condition selecting it. When `context.saveRecord` holds, the target is `prepare_record`. Transition and action objects are open in this edition. An executor must interpret their fields and resolve each referenced operation, policy and target step.

A step can declare emitted `events`, a duration in `timeout`, and a `retry` object with `maxAttempts` (at least one), `delay` and `backoff` (`fixed`, `linear` or `exponential`). These settings tell the executor how to handle a step that takes too long or fails.

Edition 0.2.0 · [JSON Schema](../../../schemas/obc/0.2.0/schema.json) · [Full example](../../../examples/obc/0.2.0/current.json)

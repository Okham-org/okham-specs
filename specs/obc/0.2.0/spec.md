# OBC · Open Business Contract

An OBC describes how work moves from one step to the next. In the Memory save workflow, a classification step sends an ordinary record to one preparation step and a test suite to another. Both paths lead to authorization before storage.

## Defining the workflow

| Part | Required | How to use it |
|---|---|---|
| Workflow | `id`, `name`, `description`, `steps` | Give the flow a qualified catalogue ID and explain its purpose. Include at least one step. The optional `version` has three numeric parts. |
| Each step | `id`, `type`, `description` | Name the step within this flow. Choose `action`, `decision`, `subflow` or `event` and explain what happens there. |
| Each workflow input or output, if declared | `name`, `type` | Give the parameter a local name and a qualified OTC type reference. Optional fields are `description`, `default` and the boolean `required` (schema default `true`). |
| `state`, if declared | `type` | Identify the type of the working state. Use `initial` to supply its starting object. |

At workflow level, `inputs` and `outputs` are lists of parameters. Within a step, those names refer to objects that map values into and out of the step. The flow and its steps can each list policy references in `policies`. Workflow `metadata` can carry additional context.

## Following a branch

In the example, the step `classify` names an OFR operation in `action.operation`. Its `transitions` use `to` for the next step and `condition` for the condition selecting it. When `context.saveRecord` holds, the target is `prepare_record`. Transition and action objects are open in this edition. An executor must interpret their fields and resolve each referenced operation, policy and target step.

A step can declare emitted `events`, a duration in `timeout`, and a `retry` object with `maxAttempts` (at least one), `delay` and `backoff` (`fixed`, `linear` or `exponential`). These settings tell the executor how to handle a step that takes too long or fails.

Edition 0.2.0 · [JSON Schema](../../../schemas/obc/0.2.0/schema.json) · [Full example](../../../examples/obc/0.2.0/current.json) · [Castellano](spec.es.md)

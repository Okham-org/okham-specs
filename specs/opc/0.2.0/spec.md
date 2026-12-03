# OPC · Open Policy Contract

An OPC gives a host a rule for deciding whether work may proceed. The Memory write policy evaluates `context.memoryWriteAllowed` before saving a record. The same flow can therefore run under different write permissions.

## Defining the policy

| Required field | Meaning |
|---|---|
| `policy`, `version` | The policy format marker and the version of this particular rule. Both use three numeric parts. |
| `id`, `name` | The qualified catalogue identifier and a readable name (2–100 characters). |
| `status` | The rule's lifecycle stage: `draft`, `active`, `deprecated` or `removed`. |
| `scope` | Where the rule applies: `global`, `service` or `capability`. |
| `condition` | Requires `expression` (text to evaluate) and `inputs` (a list of input names). The optional `language` identifies the evaluator. |
| `decision` | Describes the outcomes the host can apply. The schema requires this object and leaves the individual outcomes optional. |

An optional `target` narrows the subject through `capability`, `event`, `function`, `interaction` or a list of `operations`. The policy can include `metadata`.

## Reading the result

The example names CEL as its expression language and declares `context.memoryWriteAllowed` as its input. When the rule allows a write, `decision.allow.message` explains the outcome. The denial branch supplies a different message.

Both `allow` and `deny` accept an optional `code`, `message` and `log_level`. A `warn` outcome requires a `message` and can set `log_level`. A `constrain` outcome requires `constraints`, a list of strings, and can supply a `message`. The host supplies the actual context, evaluates the expression and enforces the result within its own permissions.

Edition 0.2.0 · [JSON Schema](../../../schemas/opc/0.2.0/schema.json) · [Full example](../../../examples/opc/0.2.0/current.json) · [Castellano](spec.es.md)

# OFR · One callable operation

An Open Function Registry (OFR) document describes one operation that a caller can request. The operation has an identifier, a name and a declared intent. Its signature describes the inputs it accepts and the results it returns. A workflow can refer to this identifier from a step. An implementation can refer to it from an [OSR document](../../osr/0.3.0/spec.md). Resolving the implementation, evaluating permissions and recording a call are responsibilities of the host.

A catalogue groups references to operations. Given a 0.2.0 registry, copy each member of `ofr.operations` into its own document. Preserve the member's identifier, signature, extensions and operation version when present. The old envelope's `version` identifies the registry format. Preserve any collection metadata with the catalogue. The 0.3.0 schema rejects the old envelope, root arrays and a root `operations` list, including on an otherwise valid definition.

## Field reference

### Document

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `id` | string | Yes | Stable identifier the caller uses to request this operation. Use at least four dot-separated segments. Each starts with a lowercase letter and continues with lowercase letters or digits. |
| `name` | string | Yes | Name displayed to the caller. |
| `intent` | string | Yes | Intended use of the operation, such as `execute`. The host interprets this value. |
| `@context` | string | No | The versioned OFR context in the JSON-LD profile. |
| `description` | string | No | What the operation does and when to use it. |
| `inputs` | array of objects | No | Parameters the caller can supply. |
| `outputs` | array of objects | No | Values the caller can expect back. |
| `sideEffects` | array of strings | No | Observable effects such as writing a record. An empty list declares none. Omission leaves the effects unspecified. |
| `version` | string | No | Version of the operation, independent of the registry format. |

### `inputs[]`, `outputs[]`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `name` | string | Yes | Name used to pass or retrieve the value. |
| `type` | string | Yes | Identifier of the OTC type used to interpret the value. |
| `required` | boolean | No | Whether the value must be present when the operation is called. Schema default: `true`. |

## Example

The [classification operation](../../../examples/ofr/0.3.0/current.json) takes a typed save request and produces a typed handoff. Its identifier is the one invoked by the first step of the [Memory save workflow](../../../examples/obc/0.2.0/current.json).

Draft 0.3.0 · [Schema](../../../schemas/ofr/0.3.0/schema.json) · [0.2.0 collection format](../0.2.0/spec.md)

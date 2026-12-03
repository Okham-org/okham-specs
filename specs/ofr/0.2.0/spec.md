# OFR · Open Function Registry

An OFR tells a caller which operation to request, what to supply and what to expect back. For example, OKHAM Memory classifies a save request before choosing how to store it. Its OFR gives this operation a stable identifier and names the types passed between the two steps.

## Field reference

Read each table within its named object. A required field must be present whenever that object is supplied. Brackets (`[]`) denote one array entry. Each object in the tables accepts additional properties.

### Document

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `ofr` | object | Yes | Registry envelope. It holds the format version and the operations offered to callers. |

### `ofr`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `version` | string | Yes | Format version used by this registry. The schema accepts a string. |
| `operations` | array of objects | Yes | Operations offered by the registry. An empty list is valid. |

### `ofr.operations[]`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `id` | string | Yes | Stable identifier the caller uses to request this operation. Use at least four dot-separated segments. Each starts with a lowercase letter and continues with lowercase letters or digits. |
| `name` | string | Yes | Name displayed to the caller. |
| `intent` | string | Yes | Intended use of the operation, such as `execute`. The host interprets this value. |
| `description` | string | No | What the operation does and when to use it. |
| `inputs` | array of objects | No | Parameters the caller can supply. |
| `outputs` | array of objects | No | Values the caller can expect back. |
| `sideEffects` | array of strings | No | Observable effects such as writing a record. An empty list declares none. Omission leaves the effects unspecified. |
| `version` | string | No | Version of the operation, independent of the registry format. |

### `ofr.operations[].inputs[]`, `ofr.operations[].outputs[]`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `name` | string | Yes | Name used to pass or retrieve the value. |
| `type` | string | Yes | Identifier of the OTC type used to interpret the value. |
| `required` | boolean | No | Whether the value must be present when the operation is called. Schema default: `true`. |

## Reading an operation

This shortened entry keeps the signature of the classifier from the full example. Here `intent` is `execute`. The schema accepts a string and leaves the vocabulary of intents to the consumer. The caller supplies `request`. The classifier returns `handoff` for the next step.

```json
{
  "ofr": {
    "version": "0.1.0",
    "operations": [
      {
        "id": "okham.memory.operation.save.classify",
        "name": "classify typed save",
        "intent": "execute",
        "inputs": [
          {"name": "request", "type": "okham.memory.type.save.request"}
        ],
        "outputs": [
          {"name": "handoff", "type": "okham.memory.type.save.classified"}
        ],
        "sideEffects": []
      }
    ]
  }
}
```

The registry, operations and parameters accept extra properties. In the full example, `metadata.hostBinding` names the adapter used by Memory. A host resolves the type references, binds the implementation and checks permission before invoking it. The `intent` string alone grants no permission.

Edition 0.2.0 · [JSON Schema](../../../schemas/ofr/0.2.0/schema.json) · [Full example](../../../examples/ofr/0.2.0/current.json)

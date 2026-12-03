# OFR · Open Function Registry

An OFR tells a caller which operation to request, what to supply and what to expect back. For example, OKHAM Memory classifies a save request before choosing how to store it. Its OFR gives this operation a stable identifier and names the types passed between the two steps.

## What a registry must contain

| Where | Required fields | What they describe |
|---|---|---|
| Document | `ofr` | Object containing the registry. |
| Inside `ofr` | `version`, `operations` | The registry format marker (a string) and the array of operation declarations. The schema accepts an empty array. |
| Each operation | `id`, `name`, `intent` | A catalogue identifier, a human-readable name and a string describing the requested use. An ID has at least four dot-separated segments. Each begins with a lowercase letter and continues with lowercase letters or digits. |
| Each entry in `inputs` or `outputs`, when supplied | `name`, `type` | The parameter name and the string that identifies its OTC type. The caller uses the name to locate the value and the type to interpret it. |

An operation can also declare its own `version`, a `description`, arrays of `inputs` and `outputs`, and `sideEffects`, an array of strings describing observable effects such as writing a record. An empty `sideEffects` array declares that the operation has none. Omitting it leaves this information unspecified. A parameter can carry a boolean `required` flag. Its schema default is `true`. This flag describes the value the operation expects when called.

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

Edition 0.2.0 · [JSON Schema](../../../schemas/ofr/0.2.0/schema.json) · [Full example](../../../examples/ofr/0.2.0/current.json) · [Castellano](spec.es.md)

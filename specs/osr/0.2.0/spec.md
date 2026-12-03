# OSR · Open Snippet Registry

An OSR publishes a reusable implementation together with the environment it needs. For example, OKHAM Docs registers a Python snippet that calls its installed search tool. Before reusing it, a consumer can inspect the code, its prerequisites and the evidence for those declarations. An [OFR](../../ofr/0.2.0/spec.md) describes the operation a caller can request.

## Registry and snippets

| Where | Required fields | Meaning |
|---|---|---|
| Registry | `osr`, `id`, `name`, `description`, `snippets` | Give the format marker, qualified identifier, name and purpose. Include at least one snippet. Optional `metadata` can describe the collection. |
| Each snippet | `id`, `name`, `version`, `language`, `content`, `execution` | Identify this implementation and its version, state its language, provide the content and describe its execution environment. |
| Structured `content` | `format`, `body` | Content can be a plain string. When it is an object, both the format and the text body are required. |

A snippet may also specify `description`, `license`, `tags`, `dependencies` and `compatibility`. Check the particular version, licence and environment before reusing its code.

## Reading the required execution profile

| Fields in `execution` | What to provide |
|---|---|
| `typeRef`, `languageRef`, `mode` | Use `okham.engineering.type.execution.profile`, a qualified language identifier, and either `executable` or `data-template`. |
| `runtime`, `operatingSystems`, `platforms`, `architectures` | Each requires `status` and `refs`. A `declared` status needs one or more distinct references. Use an empty list with `not-declared` or `not-applicable`. For a data template all four statuses must be `not-applicable`. For executable code the runtime status must be `declared` or `not-declared`. |
| `requirements` | A list of prerequisites. Each entry requires `name` and `note` and may include `versionConstraint`. |
| `evidence` | Requires `basis` (`source-declaration` or `source-inspection`), a `note` and at least one item in `pointers`. Each item identifies a source `path` and a `pointer` within it. |
| `verification` | The required literal is `not-executed-by-catalogue`. The catalogue has inspected or recorded the source without running the snippet. |

The Docs snippet explicitly lists Python 3.10+ and the local launcher in its requirements. Its evidence points to the declaration inspected by the catalogue. To establish that the snippet works on a particular machine, a consumer needs an execution result from that environment.

Edition 0.2.0 · [JSON Schema](../../../schemas/osr/0.2.0/schema.json) · [Full example](../../../examples/osr/0.2.0/current.json) · [Castellano](spec.es.md)

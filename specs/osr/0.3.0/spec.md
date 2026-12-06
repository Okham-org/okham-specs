# OSR · One snippet or template

An Open Snippet Registry (OSR) document describes one reusable implementation. Its identifier and version travel with the source, language, execution requirements and evidence. A project can publish implementations in several languages by giving each its own document. The optional `operation` field identifies the [OFR](../../ofr/0.3.0/spec.md) they implement. A data template can be published on its own.

A catalogue groups references to these documents. To migrate a 0.2.0 registry, copy each member of `snippets` to a separate file and preserve its identifier, version, source, execution profile and evidence. Keep the former collection's identity, metadata and membership with the catalogue. Pin a revision when reproducibility matters.

## Field reference

### Document

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `id` | string | Yes | Catalogue identifier of this snippet. Use at least four dot-separated segments. Each starts with a lowercase letter and continues with lowercase letters or digits. |
| `name` | string | Yes | Human-readable name of the implementation. Must be nonempty. |
| `version` | string | Yes | Version of this implementation. Use three dot-separated numbers. |
| `language` | string | Yes | Language of the source or template. Must be nonempty. |
| `content` | string or object | Yes | Source text, either directly as a string or as an object with a format and body. |
| `execution` | object | Yes | Describes the environment and the evidence for the declaration. |
| `compatibility` | array of strings | No | Compatibility information supplied by the publisher. |
| `dependencies` | array of strings | No | Dependencies named by the publisher. |
| `description` | string | No | What the implementation does. |
| `operation` | string | No | Identifier of the OFR implemented by this snippet, when known. |
| `@context` | string | No | The versioned OSR context in the JSON-LD profile. |
| `license` | string | No | Licence under which the implementation is offered. |
| `tags` | array of strings | No | Terms for finding this snippet. |

### `content`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `format` | string | Yes | Format of the source text. |
| `body` | string | Yes | Source text in the declared format. |

### `execution`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `typeRef` | string | Yes | Identifier of the execution profile type. Use `okham.engineering.type.execution.profile`. |
| `languageRef` | string | Yes | Catalogue identifier for the implementation language. Use at least four dot-separated segments. Each starts with a lowercase letter and continues with lowercase letters or digits. |
| `mode` | string | Yes | Whether the content is executable code or a data template. Allowed values are `executable`, `data-template`. |
| `runtime` | object | Yes | Runtime needed to execute the snippet. |
| `operatingSystems` | object | Yes | Operating systems covered by the declaration. |
| `platforms` | object | Yes | Target platforms covered by the declaration. |
| `architectures` | object | Yes | Processor architectures covered by the declaration. |
| `requirements` | array of objects | Yes | Prerequisites for use in the declared environment. |
| `evidence` | object | Yes | Source material supporting the environment declaration. |
| `verification` | string | Yes | Records the catalogue's verification boundary. Use `not-executed-by-catalogue`. |

For a data template, all four environment declarations must have status `not-applicable`. For executable code, the runtime status must be `declared` or `not-declared`.

### `execution.architectures`, `execution.operatingSystems`, `execution.platforms`, `execution.runtime`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `status` | string | Yes | Whether targets are declared, unspecified or inapplicable. Allowed values are `declared`, `not-declared`, `not-applicable`. |
| `refs` | array of strings | Yes | Catalogue identifiers. A declared status requires at least one. Other statuses require an empty list. Entries must be distinct. Each entry is a qualified catalogue identifier of at least four segments. |

### `execution.evidence`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `basis` | string | Yes | How the publisher obtained the environment information. Allowed values are `source-declaration`, `source-inspection`. |
| `pointers` | array of objects | Yes | Locations in the source that support the declaration. At least one entry is required. |
| `note` | string | Yes | What the source establishes. Must be nonempty. |

### `execution.evidence.pointers[]`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `path` | string | Yes | Path to the source file. Must be nonempty. |
| `pointer` | string | Yes | Location within that file. |

### `execution.requirements[]`

| Field | JSON type | Required | Meaning and constraints |
|---|---|---|---|
| `name` | string | Yes | Name of the prerequisite. Must be nonempty. |
| `note` | string | Yes | What the consumer must provide. Must be nonempty. |
| `versionConstraint` | string | No | Acceptable version or range for this prerequisite. Must be nonempty. |

## Example

The [Docs search implementation](../../../examples/osr/0.3.0/current.json) records its Python source and the inspected declaration of its runtime requirements. An execution result on a particular machine would be additional evidence.

Draft 0.3.0 · [Schema](../../../schemas/osr/0.3.0/schema.json) · [0.2.0 collection format](../0.2.0/spec.md)

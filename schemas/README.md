# Current schemas

The 0.2.0 edition has four foundation schemas and four specialised schemas. Each directory includes a JSON Schema and its manifest.

| Purpose | Schemas |
|---|---|
| Describe a system | [OBC · flows](obc/0.2.0/), [OPC · policies](opc/0.2.0/), [OFR · operations](ofr/0.2.0/), [OTC · types](otc/0.2.0/) |
| Verify work | [OLR · rules](olr/0.2.0/), [OVR · reports](ovr/0.2.0/) |
| Reuse components and code | [OUCC · UI components](oucc/0.2.0/), [OSR · snippets](osr/0.2.0/) |

Use the [active registry](../registry/contracts.json) for machine-readable discovery. To look up an earlier family such as OCC, OEC or OAP, browse the [0.1.0 schema archive](../archive/0.1.0/schemas/).

An optional [JSON-LD profile for the foundation contracts and OSR](../profiles/jsonld/0.1.0/README.md) provides reusable family contexts, profile schemas and a [machine-readable manifest](../profiles/jsonld/0.1.0/manifest.json). It is available as a draft.

The [draft index](../registry/drafts.json) also lists [OFR 0.3.0](../specs/ofr/0.3.0/spec.md) and [OSR 0.3.0](../specs/osr/0.3.0/spec.md). Each document describes one operation or one snippet. Catalogues can index many documents.

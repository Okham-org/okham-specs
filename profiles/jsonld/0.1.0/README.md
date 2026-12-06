# JSON-LD for foundation contracts and snippets

**Standards draft 0.1.0 · OBC, OPC and OTC 0.2.0 · OFR and OSR 0.3.0.** A reader can follow a workflow's policy, the operation invoked by a step and the type of its input using a JSON-LD 1.1 processor. Each family shares one context across its definitions. A new customer or repair-order type can reuse the OTC context immediately.

| Document family | What a reader can follow | Resources |
| --- | --- | --- |
| OBC | Workflow and step policies, ordered step descriptions, calls to operations and typed ports | [Context](contexts/obc.jsonld) · [Schema](schemas/obc.json) |
| OPC | The condition, its language and expression, and the declared decision as a JSON value | [Context](contexts/opc.jsonld) · [Schema](schemas/opc.json) |
| OFR | A single operation and its declared input and output types | [Context](contexts/ofr.jsonld) · [Schema](../../../schemas/ofr/0.3.0/schema.json) |
| OTC | Named fields, their declared type spelling and required flag, parent types and mixins | [Context](contexts/otc.jsonld) · [Schema](schemas/otc.json) |
| OSR | One snippet, its language and source, execution profile and optional link to an OFR | [Context](contexts/osr.jsonld) · [Schema](../../../schemas/osr/0.3.0/schema.json) |

The [shared context](contexts/common.jsonld) defines identifiers, labels, descriptions and versions. The [English vocabulary](vocabulary.jsonld) gives each OKHAM relationship a definition and an IRI. The [manifest](manifest.json) pairs each schema with its context.

## Using the profile

A producer MAY add one top-level `@context` to an existing native document. If present it MUST be the exact versioned URL for that family. For example, an OBC adds `"@context": "https://okham.org/profiles/jsonld/0.1.0/contexts/obc.jsonld"`. An OFR or OSR places it alongside the individual definition’s `id`. Collections from edition 0.2.0 can be split as described in the [OFR](../../../specs/ofr/0.3.0/spec.md) and [OSR](../../../specs/osr/0.3.0/spec.md) specifications. All native field requirements still apply. The schema validates the document; a JSON-LD processor interprets the mapped relationships.

When a consumer requires the original native schema, keep the original JSON bytes and send the context in an HTTP Link header on the `application/json` representation. For an embedded context, serve `application/ld+json`. A local reader can map the context URLs to the bundled files using its document loader. Resolve relative context imports against the context URL.

Native identifiers such as `okham.memory.policy.save.writable` are relative IRIs in this representation. Serve definitions under the same catalogue base or supply a common absolute base when expanding files offline. Within that catalogue the reference and the policy's own identifier then expand to the same IRI. The resource version is a separate value. The order of OBC steps is preserved as an RDF list; execution follows the native transitions.

The [annotated classification operation](examples/classify.jsonld) includes its context, operation identifier and typed ports in one document.

## Meaning and coverage

The OTC context describes **definitions**. A field named `device` in a repair-order definition can be listed with its declared type. Giving `device` in actual repair-order **data** the meaning of a link to a particular device requires an agreed domain term and mapping. Such terms can be shared across many types.

This profile projects the relationships in the table. Unmapped metadata, native transition logic and literal type spellings remain available in the original document. Consumers that execute contracts, verify signatures or evaluate permissions must use the authoritative native representation and their existing checks. A successful expansion alone establishes none of those results. Keep contexts pinned to the version recorded by the producer.

[JSON-LD 1.1](https://www.w3.org/TR/json-ld11/) · [Interpreting ordinary JSON using an HTTP Link](https://www.w3.org/TR/json-ld11/#interpreting-json-as-json-ld)

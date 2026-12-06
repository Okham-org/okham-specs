# OKHAM specifications

Open contracts for the information, behavior, policies and operations that people, agents and applications share.

**Release candidate 0.2.0-rc.2** · 2 December 2026. Start with the [current schemas](schemas/), the [contract map](https://okham.org/doc/) or the [mapa de contratos en castellano](https://okham.org/es/doc/).

## Current reference

| Role | Contract | Specification | Schema |
|---|---|---|---|
| Foundation | OTC — types | [0.2.0](specs/otc/0.2.0/spec.md) | [JSON](schemas/otc/0.2.0/schema.json) |
| Foundation | OBC — behavior | [0.2.0](specs/obc/0.2.0/spec.md) | [JSON](schemas/obc/0.2.0/schema.json) |
| Foundation | OPC — policies | [0.2.0](specs/opc/0.2.0/spec.md) | [JSON](schemas/opc/0.2.0/schema.json) |
| Foundation | OFR — operations | [0.2.0](specs/ofr/0.2.0/spec.md) | [JSON](schemas/ofr/0.2.0/schema.json) |
| Independent validation | OLR — rules | [0.2.0](specs/olr/0.2.0/spec.md) | [JSON](schemas/olr/0.2.0/schema.json) |
| Independent evidence | OVR — reports | [0.2.0](specs/ovr/0.2.0/spec.md) | [JSON](schemas/ovr/0.2.0/schema.json) |
| UI reuse | OUCC — components | [0.2.0](specs/oucc/0.2.0/spec.md) | [JSON](schemas/oucc/0.2.0/schema.json) |
| Implementation reuse | OSR — snippets | [0.2.0](specs/osr/0.2.0/spec.md) | [JSON](schemas/osr/0.2.0/schema.json) |

OBC orders the work, OPC governs a decision, OFR identifies the callable operations and OTC defines the data they share. Projects can adopt these contracts with their existing code. The other four families support verification and reuse.

An optional [JSON-LD profile for the foundation contracts and OSR](profiles/jsonld/0.1.0/README.md) provides reusable family contexts, profile schemas and a [machine-readable manifest](profiles/jsonld/0.1.0/manifest.json). It is available as a draft.

## Current edition and history

The [active registry](registry/contracts.json) and [version index](registry/latest.json) contain only this candidate's eight families. Historical families and editions remain in the [archive](archive/README.md), including the [complete 0.1.0 directory](archive/0.1.0/). The archive preserves the original files, dates and Git tags.

Read the [release notes](release/0.2.0-rc.2.md), [source selection](release/source-selection.json) and [migration guide](release/MIGRATION.md). Existing clients have not been switched to this candidate. A draft is not a universal compatibility claim.

## One source, separate consumers

Maintain specifications in `specs/`, schemas and discovery manifests in `schemas/`, current examples in `examples/`, and active discovery in `registry/`. The versioned schema URL in each manifest identifies the edition. Existing clients can continue to request their pinned version.

Markdown is read directly by GitHub and agents. There is no HTML generator or site build. OKHAM.org displays the English specifications with navigation in English and Spanish.

## Verification

Use an isolated environment with `uv venv`, then `uv pip install -r requirements-dev.txt`. Run `.venv/bin/python -B -m unittest discover -s tests -v`. The date-time checker is an explicit dependency; without it JSON Schema format checks can silently be skipped. Checks cover current examples, schemas, active discovery, historical preservation and OVR compatibility boundaries. They do not execute UI components or certify every integration. Dependencies are not installed automatically.

Apache-2.0: see [LICENSE](LICENSE) and [NOTICE](NOTICE).

The [draft index](registry/drafts.json) also lists [OFR 0.3.0](specs/ofr/0.3.0/spec.md) and [OSR 0.3.0](specs/osr/0.3.0/spec.md). Each document describes one operation or one snippet. Catalogues can index many documents.

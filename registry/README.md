# Active discovery

`contracts.json` lists only the eight candidate families. `latest.json` resolves their schema editions; stable remains null. `release.json` identifies the release candidate, its grouping and the historical index.

A release candidate can be evaluated before a consumer adopts it. Existing contracts/latest shapes remain simple; release status and grouping are separate. Earlier entries are in [the archive](../archive/README.md). Normative structure belongs in specs and schemas.

An optional [JSON-LD profile for the foundation contracts and OSR](../profiles/jsonld/0.1.0/README.md) provides reusable family contexts, profile schemas and a [machine-readable manifest](../profiles/jsonld/0.1.0/manifest.json). It is available as a draft.

The [draft index](../registry/drafts.json) also lists [OFR 0.3.0](../specs/ofr/0.3.0/spec.md) and [OSR 0.3.0](../specs/osr/0.3.0/spec.md). Each document describes one operation or one snippet. Catalogues can index many documents.

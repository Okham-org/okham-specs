# OUCC · Open UI Component Contract

An OUCC describes a component that a client can render. The header in the example accepts a title and subtitle. Its contract also tells a compatible renderer where to find the implementation for the `templ` engine.

## Identity and interface

| Fields | Presence | Meaning |
|---|---|---|
| `component`, `id`, `name`, `version` | Required | The component format marker, component identifier, display name and component version. The two version strings use three numeric parts. The ID starts with a letter and can also contain digits, underscores and hyphens, as in `okham_ui_header`. |
| `description`, `status`, `category`, `tags` | Optional | Describe the component and help a client find it. Categories include `layout`, `form`, `data-display`, `navigation` and `feedback`. |
| `props`, `slots`, `events` | Optional | Lists describing data the component accepts, places for child content, and signals it emits. The schema allows open objects for these entries. |
| `i18n`, `a11y` | Optional | Objects describing localisation and accessibility information for the client. |

## Choosing an implementation

The optional `profiles` list describes rendering choices. Each entry requires an `engine` and an `artifact` object. The artifact requires `kind` (`file`, `uri` or `kv`). It can include a `path` and a lowercase, 64-character hexadecimal `sha256` digest. Profile and artifact objects accept additional properties.

The example declares `title` and `subtitle` as string properties, names the `templ` engine, and gives the file path `header.templ` with its digest. A client using this profile needs to resolve that file and have a compatible engine. The digest lets it check the file's identity. Keyboard interaction and screen-reader behaviour require checks in the rendered component.

Edition 0.2.0 · [JSON Schema](../../../schemas/oucc/0.2.0/schema.json) · [Full example](../../../examples/oucc/0.2.0/current.json) · [Castellano](spec.es.md)

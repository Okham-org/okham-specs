# OTC · Open Type Contract

An OTC gives a kind of data a shared name and describes the values it can contain. For example, the Memory operation that classifies a save request expects the type `okham.memory.type.save.request`. Its OTC tells both the caller and the receiving operation what `payload` means.

## Describing a type

| Where | Required fields | Meaning |
|---|---|---|
| Type definition | `otc`, `id`, `name`, `description`, `fields` | Give the format marker, qualified type identifier, display name, purpose and a list of at least one field. |
| Each field | `name`, `type` | Use a local field name beginning with a lowercase letter. Choose a primitive (`string`, `integer`, `number`, `boolean`, `array`, `object`, `null`) or a qualified type reference prefixed with `$ref:`. |

A field can carry a `description`, a semantic tag in `meaning`, a `default` or `examples`. Its boolean `required` describes whether a value of this type must include the field. In the example, `fields` declares a required object named `payload`. A save request supplies a value for `payload`. The type definition itself describes that value.

## Constraints, relations and reuse

- Put limits on a field in `constraints`. For example, `enum` enumerates allowed values, `minLength` bounds a string, and `minimum` bounds a number. The schema also defines limits for arrays, patterns, formats and nullability.
- Use `extends` for one parent type and `mixins` for a list of type references to compose. A field can refer to another type, for example `$ref:example.orders.type.customer`. Resolving these references requires the referenced definitions.
- Use `hints.ui`, `hints.i18n`, `hints.a11y` or `hints.privacy` on a field to guide presentation and handling. A consumer implements the indicated behaviour.
- At type level, `schema` can carry JSON Schema for validating instances. `examples` supplies example values and `implementations` can describe language-specific bindings. `version`, `status`, `abstract`, `deprecated`, `deprecatedReason`, `tags` and `metadata` describe the type's lifecycle and catalogue entry.

Validate the definition against the OTC schema. To check a particular save request, resolve its type and validate the request against the rules for instances of that type.

Edition 0.2.0 · [JSON Schema](../../../schemas/otc/0.2.0/schema.json) · [Full example](../../../examples/otc/0.2.0/current.json) · [Castellano](spec.es.md)

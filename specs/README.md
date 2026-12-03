# Current specifications

Each reference describes edition 0.2.0 and links to the JSON Schema and a worked example.

| What do you need to describe? | English | Castellano |
|---|---|---|
| The steps of a workflow | [OBC](obc/0.2.0/spec.md) | [Flujo de negocio](obc/0.2.0/spec.es.md) |
| A rule that governs a decision | [OPC](opc/0.2.0/spec.md) | [Política](opc/0.2.0/spec.es.md) |
| An operation and its parameters | [OFR](ofr/0.2.0/spec.md) | [Registro de funciones](ofr/0.2.0/spec.es.md) |
| The structure of a value | [OTC](otc/0.2.0/spec.md) | [Tipo de dato](otc/0.2.0/spec.es.md) |
| The rules for a check | [OLR](olr/0.2.0/spec.md) | [Reglas de validación](olr/0.2.0/spec.es.md) |
| The findings of a check | [OVR](ovr/0.2.0/spec.md) | [Informe de validación](ovr/0.2.0/spec.es.md) |
| A reusable interface component | [OUCC](oucc/0.2.0/spec.md) | [Componente de interfaz](oucc/0.2.0/spec.es.md) |
| Code or a template for reuse | [OSR](osr/0.2.0/spec.md) | [Registro de fragmentos](osr/0.2.0/spec.es.md) |

When recording a validation, identify the schema edition and the hash of the schema used. A contract's own version and its format marker can differ from the edition of the schema that validates it. For example, the OFR example carries `ofr.version` set to `0.1.0` and validates against the 0.2.0 schema. See the [migration guide](../release/MIGRATION.md) for differences between editions.

The [0.1.0 specifications](../archive/0.1.0/specs/) are available in the edition archive.

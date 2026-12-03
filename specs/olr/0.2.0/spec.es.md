# OLR · Conjunto abierto de reglas de validación

Un OLR reúne las comprobaciones que un equipo quiere aplicar a su trabajo. Cada regla selecciona los documentos que se revisarán, identifica una comprobación que el ejecutor sabe realizar y explica qué comunicar si encuentra un problema.

## Cómo se lee una regla

| Dónde | Campos obligatorios | Significado |
|---|---|---|
| Conjunto | `rulesetId`, `version`, `metadata`, `rules` | Identifican el conjunto y su versión. `metadata.namespace` es obligatorio y empieza por `okham.`. Hace falta al menos una regla. Se puede añadir una `description`. |
| Identidad de la regla | `ruleId`, `severity`, `scope` | Identifican la regla, clasifican el hallazgo como `error`, `warn` o `info` e indican el ámbito que se revisa. |
| Selección | `selector` | Requiere `documentKind` y `globs`. Indican la clase de documento y al menos un patrón de nombres de archivo. |
| Evaluación | `assert`, `params` | Nombran la comprobación implementada por el ejecutor y le pasan sus parámetros como objeto. |
| Hallazgo | `message` | Explica qué condición ha fallado. El campo opcional `suggestedFix` puede orientar la corrección. |

## De la regla al hallazgo

La regla de Memory publicada selecciona documentos de tipo `note` en `note/*.json`. Pide la comprobación `memory.field_validation` con `params.check` igual a `FIELD-TYPE`. Un ejecutor que implementa esa comprobación contrasta el valor guardado con el contrato de su campo. Si el valor incumple el contrato, registra un error con el mensaje de la regla.

El OLR expresa qué comprobar. El [OVR](../../ovr/0.2.0/spec.es.md) recoge los hallazgos de una ejecución concreta. El esquema permite validar la estructura del OLR. Para aplicarlo hace falta un ejecutor que entienda la comprobación y sus parámetros.

Edición 0.2.0 · [Esquema JSON](../../../schemas/olr/0.2.0/schema.json) · [Ejemplo completo](../../../examples/olr/0.2.0/current.json) · [English](spec.md)

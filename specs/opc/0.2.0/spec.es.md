# OPC · Contrato abierto de política

Un OPC expresa la regla que un sistema usa para decidir si puede continuar. La política de escritura de Memory evalúa `context.memoryWriteAllowed` antes de guardar un registro. Así, el mismo flujo puede trabajar con distintos permisos de escritura.

## Cómo definir la política

| Campo obligatorio | Significado |
|---|---|
| `policy`, `version` | Marcador de formato y versión de esta regla concreta. Ambos constan de tres números. |
| `id`, `name` | Identificador cualificado del catálogo y nombre legible de entre 2 y 100 caracteres. |
| `status` | Estado de la regla: `draft`, `active`, `deprecated` o `removed`. |
| `scope` | Ámbito de aplicación: `global`, `service` o `capability`. |
| `condition` | Requiere `expression`, el texto que se evalúa, e `inputs`, la lista de nombres de entrada. El campo opcional `language` identifica el lenguaje de la expresión. |
| `decision` | Describe los resultados que puede aplicar el sistema. El objeto es obligatorio y cada resultado es opcional. |

El objeto opcional `target` permite precisar a qué se aplica la regla mediante `capability`, `event`, `function`, `interaction` o una lista de `operations`. La política admite `metadata`.

## Cómo interpretar la decisión

El ejemplo usa CEL y declara una entrada, `context.memoryWriteAllowed`. Si la regla permite escribir, `decision.allow.message` explica el resultado. La rama de denegación tiene su propio mensaje.

Tanto `allow` como `deny` admiten `code`, `message` y `log_level` opcionales. Un aviso (`warn`) necesita `message` y puede incluir `log_level`. Una restricción (`constrain`) necesita `constraints`, una lista de textos, y puede incluir `message`. El sistema que ejecuta la política aporta el contexto real, evalúa la expresión y hace cumplir la decisión dentro de sus permisos.

Edición 0.2.0 · [Esquema JSON](../../../schemas/opc/0.2.0/schema.json) · [Ejemplo completo](../../../examples/opc/0.2.0/current.json) · [English](spec.md)

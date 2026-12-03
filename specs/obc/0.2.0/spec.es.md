# OBC · Contrato de flujo de negocio

Un OBC describe cómo pasa un trabajo de un paso al siguiente. En el guardado de OKHAM Memory, un paso de clasificación envía un registro ordinario a una preparación y un conjunto de pruebas a otra. Ambos caminos pasan por la autorización antes de guardar.

## Cómo definir el flujo

| Parte | Campos obligatorios | Para qué sirven |
|---|---|---|
| Flujo | `id`, `name`, `description`, `steps` | Identifican el flujo en el catálogo, explican su propósito y enumeran sus pasos. Hace falta al menos un paso. La `version` opcional consta de tres números. |
| Cada paso | `id`, `type`, `description` | Dan al paso un nombre local y explican qué sucede en él. Los tipos admitidos son `action`, `decision`, `subflow` y `event`. |
| Cada entrada o salida del flujo, si se declara | `name`, `type` | Dan al parámetro un nombre local y una referencia a un tipo OTC. Puede incluir `description`, `default` y el indicador booleano `required` (valor predeterminado en el esquema: `true`). |
| `state`, si se declara | `type` | Identifica el tipo del estado de trabajo. `initial` permite indicar su valor inicial como objeto. |

En el flujo, `inputs` y `outputs` son listas de parámetros. En cada paso, son objetos que indican de dónde se toman los datos y dónde se entrega el resultado. Tanto el flujo como un paso pueden referenciar políticas mediante `policies`. El flujo admite información adicional en `metadata`.

## Cómo seguir una bifurcación

En el ejemplo, el paso `classify` identifica una operación OFR en `action.operation`. Sus `transitions` usan `to` para el destino y `condition` para la condición. Cuando se cumple `context.saveRecord`, el flujo continúa en `prepare_record`. Los objetos de acción y transición admiten campos abiertos en esta edición. El ejecutor interpreta esos campos y resuelve las operaciones, políticas y pasos de destino.

Un paso puede declarar los eventos que emite en `events`, una duración máxima en `timeout` y los reintentos en `retry`. Este último admite `maxAttempts` (al menos uno), `delay` y `backoff` (`fixed`, `linear` o `exponential`). Así queda explícito cómo tratar un paso que tarda demasiado o falla.

Edición 0.2.0 · [Esquema JSON](../../../schemas/obc/0.2.0/schema.json) · [Ejemplo completo](../../../examples/obc/0.2.0/current.json) · [English](spec.md)

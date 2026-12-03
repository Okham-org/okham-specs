# OVR · Informe abierto de validación

Un OVR responde a tres preguntas. ¿Qué se examinó? ¿Qué reglas se aplicaron? ¿Qué se encontró? Al conservar el informe junto al artefacto o revisión que se comprobó, otra persona puede interpretar el resultado.

## Qué contiene el informe

| Parte | Campos obligatorios | Significado |
|---|---|---|
| Documento | `ovr`, `run`, `summary`, `issues` | Marcador de formato, datos de la ejecución, recuento y lista de hallazgos. `issues` puede ser una lista vacía. El objeto opcional `metadata` admite datos adicionales. |
| `run` | `runId`, `timestamp`, `tool`, `rulesets`, `target` | Identifican la ejecución, su fecha y hora, la herramienta, los conjuntos de reglas y el objeto examinado. `rulesets` requiere al menos un identificador de texto. `baseline` puede indicar una referencia de comparación. |
| `summary` | `errors`, `warnings`, `infos` | Tres enteros no negativos. Cada uno debe coincidir con el número de entradas `error`, `warn` o `info` en los `issues` del informe. Esa igualdad se comprueba por separado de la validación del esquema JSON. |
| Cada hallazgo | `ruleId`, `severity`, `message`, `file`, `jsonPointer`, `evidence` | Identifican la regla, clasifican y explican el hallazgo, lo sitúan en el documento y aportan la evidencia. `evidence` admite cualquier valor JSON. |

Un hallazgo puede añadir `line` o `column` (se cuentan desde uno), una corrección en `suggestedFix` y el origen en `source`. Cuando sea necesario reproducir la comprobación, conviene registrar la versión o el hash del conjunto de reglas si el identificador por sí solo resulta insuficiente.El almacén de Memory comprueba además que las rutas de archivo relativas sean seguras y rechaza contenidos distintos enviados con un identificador de ejecución ya usado.

## Cómo interpretar un informe sin hallazgos

El ejemplo tiene la lista vacía y los tres contadores a cero. En los metadatos también aparecen `tests: 3` y `skipped: 1`. El lector puede saber que el informe contiene cero hallazgos y que una prueba se omitió. Son medidas distintas.

En un informe paginado el resumen cuenta los hallazgos de esa página. Memory puede guardar el total en `metadata.totalSummary`, derivar el identificador de ejecución de los datos evaluados y su resultado, y usar la fecha de actualización del objeto. Para saber si hubo una ejecución nueva hay que conocer qué fecha registra el productor.

Edición 0.2.0 · [Esquema JSON](../../../schemas/ovr/0.2.0/schema.json) · [Ejemplo completo](../../../examples/ovr/0.2.0/current.json) · [English](spec.md)

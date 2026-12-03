# OSR · Registro abierto de fragmentos de código

Un OSR publica una implementación reutilizable junto con los requisitos de su entorno. Por ejemplo, OKHAM Docs registra un fragmento en Python que llama a su herramienta de búsqueda instalada. Quien quiera reutilizarlo puede revisar el código, saber qué necesita y localizar la fuente de esa información. El [OFR](../../ofr/0.2.0/spec.es.md) describe la operación que se puede solicitar.

## Registro y fragmentos

| Dónde | Campos obligatorios | Significado |
|---|---|---|
| Registro | `osr`, `id`, `name`, `description`, `snippets` | Marcador de formato, identificador cualificado, nombre y propósito. Hace falta al menos un fragmento. `metadata` permite describir la colección. |
| Cada fragmento | `id`, `name`, `version`, `language`, `content`, `execution` | Identifican la implementación y su versión, indican el lenguaje, contienen el código o plantilla y describen el entorno de ejecución. |
| `content` estructurado | `format`, `body` | El contenido puede ser texto. Si se usa un objeto, son obligatorios tanto el formato como el cuerpo de texto. |

Un fragmento admite además `description`, `license`, `tags`, `dependencies` y `compatibility`. Para reutilizarlo conviene comprobar su versión, su licencia y el entorno que necesita.

## Cómo leer el perfil obligatorio de ejecución

| Campos de `execution` | Qué se declara |
|---|---|
| `typeRef`, `languageRef`, `mode` | El tipo fijo `okham.engineering.type.execution.profile`, un identificador cualificado de lenguaje y el modo `executable` o `data-template`. |
| `runtime`, `operatingSystems`, `platforms`, `architectures` | Cada objeto requiere `status` y `refs`. Con `declared` hace falta al menos una referencia y todas deben ser distintas. Con `not-declared` o `not-applicable` la lista va vacía. Una plantilla usa `not-applicable` en los cuatro objetos. Para código ejecutable, el estado del runtime debe ser `declared` o `not-declared`. |
| `requirements` | Lista de requisitos. Cada entrada necesita `name` y `note` y puede incluir `versionConstraint`. |
| `evidence` | Requiere `basis` (`source-declaration` o `source-inspection`), una `note` y al menos una entrada en `pointers`. Cada entrada da la ruta `path` y un `pointer` dentro de esa fuente. |
| `verification` | El valor obligatorio es `not-executed-by-catalogue`. Deja constancia de que el catálogo no ha ejecutado el fragmento. |

El fragmento de Docs indica en sus requisitos Python 3.10 o posterior y el lanzador local. Su evidencia señala la declaración que inspeccionó el catálogo. Para acreditar que funciona en una máquina concreta hace falta el resultado de una ejecución en ese entorno.

Edición 0.2.0 · [Esquema JSON](../../../schemas/osr/0.2.0/schema.json) · [Ejemplo completo](../../../examples/osr/0.2.0/current.json) · [English](spec.md)

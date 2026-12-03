# OUCC · Contrato abierto de componente de interfaz

Un OUCC describe un componente que un cliente puede representar. La cabecera del ejemplo acepta un título y un subtítulo. Su contrato también indica dónde encontrar la implementación para el motor `templ`.

## Identidad e interfaz

| Campos | Presencia | Significado |
|---|---|---|
| `component`, `id`, `name`, `version` | Obligatorios | Marcador de formato, identificador del componente, nombre legible y versión del componente. Los dos campos de versión constan de tres números. El identificador empieza por una letra y puede incluir dígitos, guiones y guiones bajos, como en `okham_ui_header`. |
| `description`, `status`, `category`, `tags` | Opcionales | Describen el componente y ayudan a encontrarlo. Las categorías son `layout`, `form`, `data-display`, `navigation` y `feedback`. |
| `props`, `slots`, `events` | Opcionales | Listas que describen los datos que acepta, los espacios para contenido anidado y los eventos que emite. El esquema admite objetos abiertos en estas listas. |
| `i18n`, `a11y` | Opcionales | Objetos con información de localización y accesibilidad para el cliente. |

## Cómo elegir una implementación

La lista opcional `profiles` describe las opciones de representación. Cada perfil requiere un `engine` y un objeto `artifact`. El artefacto requiere `kind` (`file`, `uri` o `kv`). Puede incluir una ruta en `path` y un hash `sha256` de 64 caracteres hexadecimales en minúsculas. Tanto el perfil como el artefacto admiten propiedades adicionales.

El ejemplo declara las propiedades de texto `title` y `subtitle`, identifica el motor `templ` y da la ruta `header.templ` con su hash. Para usar ese perfil, el cliente necesita localizar el archivo y disponer de un motor compatible. El hash permite comprobar la identidad del archivo. El manejo con teclado y la respuesta del lector de pantalla se comprueban sobre el componente representado.

Edición 0.2.0 · [Esquema JSON](../../../schemas/oucc/0.2.0/schema.json) · [Ejemplo completo](../../../examples/oucc/0.2.0/current.json) · [English](spec.md)

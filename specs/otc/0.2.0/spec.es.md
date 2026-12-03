# OTC · Contrato abierto de tipos

Un OTC da un nombre compartido a un tipo de dato y describe qué valores admite. Por ejemplo, la operación de Memory que clasifica una solicitud de guardado espera el tipo `okham.memory.type.save.request`. Su OTC permite que quien envía la solicitud y quien la recibe interpreten `payload` del mismo modo.

## Cómo describir un tipo

| Dónde | Campos obligatorios | Significado |
|---|---|---|
| Definición del tipo | `otc`, `id`, `name`, `description`, `fields` | Marcador de formato, identificador cualificado, nombre legible, propósito y lista de al menos un campo. |
| Cada campo | `name`, `type` | El nombre local empieza por una letra minúscula. El tipo puede ser primitivo (`string`, `integer`, `number`, `boolean`, `array`, `object`, `null`) o una referencia cualificada con el prefijo `$ref:`. |

Cada campo admite una `description`, una etiqueta semántica en `meaning`, un valor predeterminado en `default` o valores de ejemplo en `examples`. El indicador booleano `required` señala si ese campo debe aparecer en los datos. En el ejemplo, `fields` declara obligatorio un objeto llamado `payload`. El OTC describe ese objeto. Una solicitud de guardado concreta aporta su valor.

## Restricciones, relaciones y reutilización

- `constraints` expresa límites sobre un campo. Por ejemplo, `enum` enumera los valores admitidos, `minLength` fija la longitud mínima de un texto y `minimum` el mínimo de un número. El esquema también define límites de listas, patrones, formatos y admisión de valores nulos.
- `extends` identifica un tipo padre. `mixins` enumera tipos que se pueden combinar. Un campo puede referirse a otro tipo, por ejemplo `$ref:example.orders.type.customer`. Para resolver estas relaciones hay que disponer de las definiciones referenciadas.
- `hints.ui`, `hints.i18n`, `hints.a11y` y `hints.privacy` orientan la presentación y el tratamiento del campo. La aplicación implementa el comportamiento indicado.
- En la definición del tipo, `schema` puede contener un esquema JSON para validar instancias. `examples` aporta ejemplos e `implementations` describe correspondencias con lenguajes concretos. `version`, `status`, `abstract`, `deprecated`, `deprecatedReason`, `tags` y `metadata` describen su ciclo de vida y su ficha de catálogo.

Para comprobar una **definición**, usa el esquema de OTC. Para comprobar una **solicitud de guardado**, resuelve su tipo y aplica las reglas que ese tipo establece para sus datos.

Edición 0.2.0 · [Esquema JSON](../../../schemas/otc/0.2.0/schema.json) · [Ejemplo completo](../../../examples/otc/0.2.0/current.json) · [English](spec.md)

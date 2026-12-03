# OFR · Registro abierto de funciones

Un OFR permite saber qué operación pedir, qué datos entregarle y qué devuelve. Por ejemplo, OKHAM Memory clasifica una solicitud de guardado antes de elegir cómo almacenarla. Su OFR da un identificador a esa operación y describe los tipos de datos que pasan de un paso al siguiente.

## Qué debe contener un registro

| Dónde | Campos obligatorios | Qué describen |
|---|---|---|
| Documento | `ofr` | Objeto que contiene el registro. |
| Dentro de `ofr` | `version`, `operations` | El marcador de versión del formato (una cadena de texto) y la lista de operaciones. El esquema admite una lista vacía. |
| Cada operación | `id`, `name`, `intent` | Un identificador de catálogo, un nombre legible y un texto que describe el uso previsto. El identificador tiene al menos cuatro segmentos separados por puntos. Cada segmento empieza por una letra minúscula y continúa con minúsculas o dígitos. |
| Cada parámetro de `inputs` u `outputs`, si se declaran | `name`, `type` | El nombre del parámetro y el identificador de su tipo OTC. El nombre permite localizar el valor y el tipo indica cómo interpretarlo. |

Una operación también puede declarar su propia `version`, una `description`, listas de entradas (`inputs`) y salidas (`outputs`), y una lista de efectos observables (`sideEffects`), como escribir un registro. Una lista vacía declara que la operación carece de efectos secundarios. Omitirla deja ese dato sin especificar. Cada parámetro admite además el indicador booleano `required`, cuyo valor predeterminado en el esquema es `true`. Indica si la operación necesita ese valor al invocarla.

## Cómo leer una operación

Esta versión abreviada conserva la firma del clasificador del ejemplo completo. Aquí `intent` vale `execute`. El esquema admite un texto y deja al consumidor la interpretación de ese vocabulario. Quien lo llama entrega `request` y el clasificador devuelve `handoff`, que recibe el paso siguiente.

```json
{
  "ofr": {
    "version": "0.1.0",
    "operations": [
      {
        "id": "okham.memory.operation.save.classify",
        "name": "classify typed save",
        "intent": "execute",
        "inputs": [
          {"name": "request", "type": "okham.memory.type.save.request"}
        ],
        "outputs": [
          {"name": "handoff", "type": "okham.memory.type.save.classified"}
        ],
        "sideEffects": []
      }
    ]
  }
}
```

El registro, las operaciones y los parámetros admiten propiedades adicionales. En el ejemplo completo, `metadata.hostBinding` identifica el adaptador de Memory. El sistema que ejecuta la llamada resuelve los tipos, localiza la implementación y comprueba los permisos. Declarar una intención en `intent` no concede acceso.

Edición 0.2.0 · [Esquema JSON](../../../schemas/ofr/0.2.0/schema.json) · [Ejemplo completo](../../../examples/ofr/0.2.0/current.json) · [English](spec.md)

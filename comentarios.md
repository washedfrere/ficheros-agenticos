# Comentarios

Qué decide: qué se documenta, dónde y qué no se comenta. El código explica la mecánica; los comentarios explican decisiones. Un comentario que repite el código es ruido que se queda obsoleto.

## Cabecera de fichero

Todo fichero fuente empieza con este bloque. Es obligatorio, también en ficheros de tipos y de estilos; solo se omiten los generados.

```ts
/**
 * Qué: cálculo del total de un pedido.
 * Responsabilidad: sumar líneas, aplicar descuentos y redondear a céntimos.
 * Depende de: LineaPedido y Descuento; no accede a red ni a almacenamiento.
 * Notas: los importes se manejan en céntimos para evitar errores de coma flotante.
 */
```

Cuatro campos, en este orden y con estos nombres:

| Campo | Contenido |
|---|---|
| `Qué:` | Una frase con el resultado que produce el fichero |
| `Responsabilidad:` | Qué incluye y, si hay duda, qué no incluye |
| `Depende de:` | Tipos, módulos o servicios externos; `ninguna` si no hay |
| `Notas:` | Invariantes, supuestos, decisiones no obvias o `ninguna` |

En CSS, HTML y SQL se usa la sintaxis de comentario del lenguaje, con los mismos cuatro campos.

## Funciones exportadas

Toda función exportada lleva docstring. Las internas solo cuando su lógica no se lee en diez segundos.

```ts
/**
 * Calcula el total de un pedido aplicando los descuentos vigentes.
 *
 * @param lineas - Líneas del pedido; nunca vacío.
 * @returns Total en céntimos, redondeado al entero más cercano.
 * @throws {ErrorDeDominio} Si alguna línea tiene cantidad negativa.
 */
export function calcularTotal(lineas: readonly LineaPedido[]): number {
```

- La primera línea es una frase completa con punto, en imperativo impersonal: «Calcula…», «Devuelve…».
- `@param` y `@returns` solo cuando el nombre o el tipo no bastan; `@throws` siempre que haya error propio.
- Sin docstring en funciones triviales (`toCents`, `esVacio`) ni en las que el nombre ya lo dice todo.

## Comentarios funcionales

Explican **por qué**, no **qué**. Una línea, encima del código afectado, con `//` y un espacio.

```ts
// Los importes llegan en céntimos; se redondea una sola vez al final para no acumular error.
const total = lineas.reduce((suma, linea) => suma + linea.importe, 0)
```

- Máximo una línea de 100 caracteres. Si hace falta más, el código necesita un nombre mejor o una función.
- Se escriben en presente y en impersonal: «Se redondea…», no «yo redondeo…» ni «redondeamos…».
- Se actualizan en el mismo commit que el código. Un comentario desfasado es un error.

## Qué no se comenta

- Código obvio: `// incrementa el contador` sobre `contador++`.
- Código comentado. Git es el archivo; si hace falta recuperarlo, está en el historial.
- Autoría, fechas y changelog. Eso es `git log`.
- Separadores decorativos: `// ===== SECCIÓN =====`, `// *****`.
- El tipo repetido en prosa: `// string con el nombre`.
- Números de ticket sueltos. Se enlaza el issue en el PR, no en el código.

## TODO y FIXME

Formato obligatorio, con responsable, fecha e issue:

```ts
// TODO(dfroi, 2026-12-31, #123): sustituir por la API definitiva de precios.
```

Sin responsable o sin issue, no se acepta. Un `TODO` sin fecha se revisa en el siguiente *pull request*.

## Idioma y estilo

- Español, frase completa, punto final en los bloques y en las cabeceras.
- Sin emojis, sin mayúsculas sostenidas, sin signos de exclamación.
- Una idea por comentario; sin párrafos dentro de una función.
- Los términos técnicos en su idioma original, sin traducir a medias: `fetch`, `payload`, `timeout`.

## Ficheros generados

```ts
// generado por generar-tipos-api; no editar a mano.
```

La cabecera de cuatro campos no aplica, pero el aviso es obligatorio y el fichero queda excluido de lint.

## Ejemplo

Incorrecto:

```ts
// suma los precios
const total = lineas.reduce((suma, linea) => suma + linea.precio * linea.cantidad, 0)
// const totalConIva = total * 1.21
```

Dos problemas: el comentario repite el código y hay código muerto comentado.

Correcto:

```ts
// Se calcula sin IVA: el impuesto se aplica en el límite de la API para no duplicarlo.
const total = lineas.reduce((suma, linea) => suma + linea.precio * linea.cantidad, 0)
```

## Verificación

- [ ] Todo fichero fuente tiene la cabecera de cuatro campos.
- [ ] Toda función exportada tiene docstring con resumen y errores.
- [ ] Los comentarios explican por qué, no qué.
- [ ] No hay código comentado, separadores decorativos ni autoría.
- [ ] Los `TODO` tienen responsable, fecha e issue.

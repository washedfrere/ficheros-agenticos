# Comentarios

Qué decide: qué se documenta, dónde y qué no se comenta. El código explica la mecánica; los comentarios explican decisiones. En una extensión, el comentario que justifica un permiso o un ciclo de vida evita que el siguiente cambio rompa la seguridad o el service worker.

## Cabecera de fichero

Todo módulo TypeScript y toda página de entrypoint empieza con este bloque. En HTML no se añade; el CSS puede llevar un comentario de cabecera si define estilos propios.

```ts
/**
 * Qué: guardado y lectura tipada de las opciones de la extensión.
 * Responsabilidad: serializar, validar y versionar las claves de storage.
 * Depende de: browser.storage y los tipos de opciones; no accede al DOM.
 * Notas: la clave incluye versión para poder migrar el formato sin perder datos.
 */
```

Cuatro campos, en este orden y con estos nombres:

| Campo | Contenido |
|---|---|
| `Qué:` | Una frase con el resultado que produce el fichero |
| `Responsabilidad:` | Qué incluye y, si hay duda, qué no incluye |
| `Depende de:` | Tipos, módulos o APIs; `ninguna` si no hay |
| `Notas:` | Invariantes, supuestos, decisiones no obvias o `ninguna` |

## Funciones y tipos públicos

Toda función exportada y todo tipo de mensaje lleva JSDoc. Las internas solo cuando su lógica no se lee en diez segundos.

```ts
/**
 * Guarda las opciones validadas y devuelve el resultado de la operación.
 *
 * @param opciones - Opciones completas; se validan antes de escribir.
 * @returns Resultado tipado con `ok` y, si falla, un código.
 * @throws {ErrorDeExtension} Si el almacenamiento no está disponible.
 */
export async function guardarOpciones(opciones: OpcionesExtension): Promise<Resultado> {
```

- La primera línea es una frase completa con punto, en imperativo impersonal: «Guarda…», «Valida…».
- `@param`, `@returns` y `@throws` solo cuando el nombre o el tipo no bastan.
- Sin JSDoc en funciones triviales ni en las que el nombre ya lo dice todo.
- La unión de mensajes documenta cada variante con `tipo` y `payload`.

## Comentarios funcionales

Explican **por qué**, no **qué**. Una línea, encima del código afectado, con `//` y un espacio.

```ts
// El service worker se suspende: el estado se relee de storage al arrancar, no se guarda en una variable global.
const opciones = await cargarOpciones()
```

- Máximo una línea de 100 caracteres. Si hace falta más, el código necesita un nombre mejor o una función.
- Se escriben en presente y en impersonal: «Se relee…», no «yo releo…».
- Se actualizan en el mismo commit que el código. Un comentario desfasado es un error.
- En la extensión, se comenta el motivo de un permiso, de un `onMessage` o de una inyección en Shadow DOM; no se comenta cada `addEventListener`.

## Qué no se comenta

- Código obvio: `// incrementa el contador` sobre `contador++`.
- Código comentado. Git es el archivo; si hace falta recuperarlo, está en el historial.
- Autoría, fechas y changelog. Eso es `git log`.
- Separadores decorativos: `// ===== SECCIÓN =====`.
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
- Los términos técnicos en su idioma original, sin traducir a medias: `service worker`, `content script`, `storage`, `permissions`.

## Ficheros generados

```ts
// generado por WXT; no editar a mano.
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

- [ ] Todo módulo y entrypoint tiene la cabecera de cuatro campos.
- [ ] Toda función exportada y todo tipo de mensaje tiene JSDoc.
- [ ] Los permisos y el ciclo de vida están comentados donde no son obvios.
- [ ] Los comentarios explican por qué, no qué.
- [ ] No hay código comentado, separadores decorativos ni autoría.
- [ ] Los `TODO` tienen responsable, fecha e issue.

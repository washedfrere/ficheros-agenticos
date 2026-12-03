# Comentarios

Qué decide: qué se documenta, dónde y qué no se comenta. El código explica la mecánica; los comentarios explican decisiones. En un sitio de contenido, el frontmatter documenta el artículo y el código documenta cómo se genera la página.

## Cabecera de fichero

Todo módulo TypeScript, página, layout y componente `.astro` empieza con este bloque. En Markdown/MDX, la cabecera es el frontmatter; no se añade un comentario de código.

```ts
/**
 * Qué: construcción de los metadatos SEO de un artículo.
 * Responsabilidad: título, descripción, canonical y Open Graph.
 * Depende de: modelo de artículo y configuración del sitio; no accede a red.
 * Notas: la descripción se recorta a 160 caracteres sin cortar palabras.
 */
```

Cuatro campos, en este orden y con estos nombres:

| Campo | Contenido |
|---|---|
| `Qué:` | Una frase con el resultado que produce el fichero |
| `Responsabilidad:` | Qué incluye y, si hay duda, qué no incluye |
| `Depende de:` | Tipos, módulos o servicios externos; `ninguna` si no hay |
| `Notas:` | Invariantes, supuestos, decisiones no obvias o `ninguna` |

En `.astro`, el bloque va dentro del frontmatter, al principio:

```astro
---
/**
 * Qué: tarjeta de resumen de un artículo.
 * Responsabilidad: título, fecha, etiquetas y enlace.
 * Depende de: modelo de artículo y estilos de tarjeta.
 * Notas: no consulta la colección; recibe el artículo por props.
 */
---
```

## Funciones y tipos públicos

Toda función exportada y toda interfaz de props lleva JSDoc. Las internas solo cuando su lógica no se lee en diez segundos.

```ts
/**
 * Formatea una fecha ISO en el formato largo de español.
 *
 * @param fecha - Fecha en UTC; no se acepta una cadena vacía.
 * @returns Texto como «3 de diciembre de 2026».
 * @throws {ErrorDeContenido} Si la fecha no es válida.
 */
export function formatearFecha(fecha: string): string {
```

- La primera línea es una frase completa con punto, en imperativo impersonal: «Formatea…», «Construye…».
- `@param`, `@returns` y `@throws` solo cuando el nombre o el tipo no bastan; `@throws` siempre que haya error propio.
- Sin JSDoc en funciones triviales ni en las que el nombre ya lo dice todo.
- La interfaz de props documenta cada campo con `/** ... */` si el nombre no es evidente.

## Comentarios funcionales

Explican **por qué**, no **qué**. Una línea, encima del código afectado, con `//` y un espacio.

```ts
// La canonical va sin barra final para que coincida con la URL que genera el sitemap.
const canonical = new URL(ruta, sitio).toString()
```

- Máximo una línea de 100 caracteres. Si hace falta más, el código necesita un nombre mejor o una función.
- Se escriben en presente y en impersonal: «Se recorta…», no «yo recorto…».
- Se actualizan en el mismo commit que el código. Un comentario desfasado es un error.
- En Astro, se comenta el motivo de una isla `client:*`, de una exclusión de `getStaticPaths` o de un `<script>`; no se comenta cada etiqueta.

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
- Los términos técnicos en su idioma original, sin traducir a medias: `build`, `slug`, `frontmatter`, `island`.

## Ficheros generados

```ts
// generado por generar-indice; no editar a mano.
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

- [ ] Todo módulo, página, layout y componente tiene la cabecera de cuatro campos.
- [ ] Toda función exportada y toda interfaz de props tiene JSDoc.
- [ ] Los comentarios explican por qué, no qué.
- [ ] No hay código comentado, separadores decorativos ni autoría.
- [ ] Los `TODO` tienen responsable, fecha e issue.
- [ ] El contenido usa frontmatter, no comentarios de cabecera.

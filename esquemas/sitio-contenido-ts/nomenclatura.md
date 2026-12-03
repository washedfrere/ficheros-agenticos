# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el fichero; en un sitio de contenido, además, el slug y el frontmatter son parte del contrato editorial y de la URL pública.

## Idioma

- Identificadores, componentes, rutas, campos de frontmatter y contenido: **español**.
- Nombres de Astro, TypeScript y estándares conservan su forma original: `pages`, `layouts`, `components`, `content`, `getCollection`, `Props`, `SEO`, `RSS`, `HTML`.
- Prohibido mezclar idiomas en un mismo identificador: `getArticulo`, `articuloList` y `fetchPosts` son incorrectos.
- Sin tildes ni `ñ` en identificadores, rutas ni slugs: `anio`, `numero`, `senal`, `diseno`. En el texto visible, ortografía completa.

## Ficheros y carpetas

- `kebab-case` para páginas, layouts, componentes y módulos: `tarjeta-articulo.astro`, `formatear-fecha.ts`.
- Astro exige `src/pages`, `src/layouts`, `src/components`, `src/content` y `src/styles` en inglés; son nombres de plataforma y no se traducen.
- Una colección en plural y en español: `src/content/articulos/`.
- Un artículo por fichero, con el slug como nombre: `primer-articulo.md`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `src/pages/<ruta>.astro` | Ruta del sitio |
| `src/layouts/<nombre>.astro` | Estructura común y metadatos |
| `src/components/<nombre>.astro` | Componente de interfaz |
| `src/content.config.ts` | Esquema de colecciones |
| `src/content/<coleccion>/<slug>.md` | Contenido versionado |
| `src/nucleo/<accion>.ts` | Función pura |
| `src/styles/global.css` | Carga de Olivar y estilos base |
| `prueba_<modulo>.ts` | Pruebas del módulo, en `pruebas/` |
| `*.spec.ts` | Pruebas e2e de Playwright |

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `camelCase`, sustantivo | `totalArticulos` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_ETIQUETAS` |
| Función | `camelCase`, verbo | `formatearFecha` |
| Booleano | `es` / `hay` / `tiene` / `puede` | `esVisible`, `hayErrores` |
| Componente | `PascalCase` | `TarjetaArticulo` |
| Interfaz de props | `PascalCase` + `Props` | `TarjetaArticuloProps` |
| Tipo | `PascalCase` | `Articulo` |
| Colección | plural, `kebab-case` | `articulos`, `documentacion` |
| Slug | `kebab-case`, sin tildes | `primer-articulo` |
| Campo de frontmatter | `snake_case` | `fecha_publicacion`, `imagen_alt` |
| Clase CSS | `kebab-case` | `tarjeta-articulo` |
| Token CSS | `--kebab-case` en español | `--texto-suave` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `seo`, `rss`, `css`, `html`, `json`, `mdx`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res`, `btn` están prohibidas; se escribe `boton`.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `noVisible`; `esValido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `cargarArticulos`, no `hacerFetch`.
- Singular para un elemento, plural para una colección: `articulo` / `articulos`; `etiqueta` / `etiquetas`.
- La unidad va en el nombre cuando no es obvia: `tiempoMs`, `tamanoBytes`, `precioCentimos`.
- Prefijos húngaros prohibidos: `strNombre`, `listaArticulos`, `objArticulo`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases y tipos, solo la primera letra del acrónimo: `ClienteHttp`, `UrlBase`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.

## Rutas y slugs

- Rutas en español, minúsculas y `kebab-case`: `/articulos`, `/sobre-mi`, `/articulos/primer-articulo`.
- Sin verbos ni fechas en la ruta: `/articulos`, no `/ver-articulos`.
- El slug sale del nombre del fichero, no del título; cambiarlo exige redirección.
- Un slug no lleva tildes, `ñ`, mayúsculas ni espacios: `diseno-de-interfaces`.
- Las fechas van en el frontmatter, no en la URL.
- Las rutas dinámicas usan `[...slug].astro` o `[slug].astro`, con `getStaticPaths`.
- Una ruta antigua se redirige; no se deja un 404 silencioso.

## Frontmatter y contenido

- Campos obligatorios: `titulo`, `descripcion`, `fecha_publicacion`, `autor`, `etiquetas`.
- Campos opcionales: `imagen`, `imagen_alt`, `borrador`, `actualizado_en`.
- `descripcion` es la meta description: entre 50 y 160 caracteres, sin HTML.
- `etiquetas` es una lista de slugs en minúsculas; sin duplicados.
- `borrador: true` excluye el artículo del build de producción.
- `imagen_alt` es obligatorio si hay `imagen`; describe la imagen, no la repite.
- El cuerpo no repite el título en un `#`; el layout lo pinta.
- Los enlaces internos usan rutas relativas al sitio y se comprueban en CI.

## Glosario

| Término | Definición |
|---|---|
| `articulo` | Contenido de una colección con slug y frontmatter |
| `layout` | Estructura HTML común con metadatos |
| `isla` | Componente interactivo con `client:*` |
| `slug` | Identificador estable de la URL |
| `borrador` | Contenido que no se publica en producción |

## Pruebas

- Ficheros `prueba_<modulo>.ts` en `pruebas/unidad/`.
- E2E `*.spec.ts` en `pruebas/e2e/`.
- Sin nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de contenido usan el esquema, no cadenas sueltas.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `tarjeta-articulo.astro` | `TarjetaArticulo.astro` | Formato de fichero |
| `formatearFecha` | `formatDate` | Idioma |
| `esVisible` | `visible` | Booleano sin prefijo |
| `fecha_publicacion` | `fechaPublicacion` | Frontmatter en snake_case |
| `diseno-de-interfaces` | `Diseño de Interfaces` | Slug |
| `--texto-suave` | `--muted-text` | Token en español |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Ficheros en `kebab-case`; componentes en `PascalCase`.
- [ ] Rutas y slugs en minúsculas, sin tildes ni espacios.
- [ ] Frontmatter en `snake_case` y campos obligatorios completos.
- [ ] Cada término de dominio nuevo está en el glosario.

# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, Astro, CSS, SEO, rendimiento y contenido. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Node.js 22 · TypeScript 5.
- Generador: Astro 5 con salida estática.
- Gestor de paquetes: pnpm.
- Contenido: colecciones Markdown/MDX en `src/content/`.
- Formato y lint: Prettier + ESLint + `astro check`.
- Pruebas: Vitest + Playwright + axe.
- Tema visual: Olivar (`sistema-visual-normalizado/`).

Si el proyecto cambia de generador o de hosting, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

## Formato

Prettier es la autoridad y no se discute en revisión.

| Opción | Valor |
|---|---|
| Ancho de línea | 100 |
| Indentación | 2 espacios |
| Comillas | Simples en TS; dobles en HTML, Astro y CSS |
| Punto y coma | Sí en TS y frontmatter; el template no lleva |
| Coma final | `all` |
| Fin de línea | `LF` |
| Newline final | Sí |
| Plugin | `prettier-plugin-astro` |

El formateador se ejecuta antes de cada commit. Un cambio que solo reformatea se separa del cambio funcional. `astro check` valida tipos y plantillas.

## Imports

Cuatro grupos, separados por una línea en blanco y ordenados alfabéticamente:

1. Módulos de Node (`node:`).
2. Dependencias externas (`astro:*`, paquetes).
3. Módulos internos con alias (`@/`).
4. Relativos y estilos.

```ts
import path from 'node:path'

import { getCollection } from 'astro:content'

import type { Articulo } from '@/nucleo/articulos'
import { formatearFecha } from '@/nucleo/fechas'

import './global.css'
```

- `import type` para lo que solo se usa como tipo.
- Sin comodines (`import * as`) salvo namespaces reales.
- Sin `require`.
- Exportaciones con nombre; `export default` solo donde Astro lo exige (páginas, layouts, componentes).
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores y validación

- El esquema de contenido valida el frontmatter en build; un artículo inválido rompe el build y no se publica.
- `ErrorDeContenido` para datos editoriales inválidos; mensaje con fichero y campo.
- Prohibido `any`; los datos externos se validan con el esquema o con una guarda.
- Prohibido `@ts-ignore`; si es imprescindible, `@ts-expect-error` con el motivo en la misma línea.
- Una ruta dinámica sin `getStaticPaths` falla en build; no se deja una página vacía.
- Un enlace interno roto se detecta en CI; no se publica.
- La página 404 es parte del sitio y usa el mismo layout.

## Registro

- El sitio estático no registra en el cliente; no hay `console.log` en producción.
- Los scripts de build pueden escribir en `stdout`; usan `console.info` y salen con código distinto de cero si fallan.
- La analítica, si existe, se carga tras consentimiento y no envía datos personales.
- No se registran rutas con identificadores personales ni parámetros sensibles.

## Astro

- Salida estática por defecto; `output: 'static'` en `astro.config.mjs`.
- El contenido se lee con `getCollection` y se filtra `borrador: false` en producción.
- `getStaticPaths` genera una ruta por artículo; el slug es estable y una ruta antigua se redirige. En Astro 5, el identificador de la entrada es `id` y se usa como slug.
- Sin JavaScript de cliente por defecto; una isla `client:*` se justifica y se documenta.
- Los componentes `.astro` no llevan estado; la interactividad vive en una isla pequeña.
- Las imágenes se procesan con `astro:assets`; `public/` solo para favicon, robots y manifest.
- El layout base construye título, descripción, canonical, Open Graph y Twitter Card.
- El sitemap y el RSS se generan en build; no se mantienen a mano.
- La página se prueba con JavaScript desactivado; el contenido debe leerse igual.

## CSS y sistema visual

- El CSS global importa `fuentes.css` y `tokens.css` de Olivar antes de los estilos de componentes; la ruta se resuelve desde `src/styles/` hacia `sistema-visual-normalizado/`.
- Ningún color literal fuera de `:root`; los tonos nuevos se derivan con `color-mix()`.
- Tipografía Abel autoalojada; sin CDN ni `@import` remoto.
- Los componentes usan clases `kebab-case` y tokens; sin estilos en línea salvo variables dinámicas.
- Foco visible, contraste mínimo 4,5:1, objetivos táctiles de 44 px y `prefers-reduced-motion`.
- El contenido se lee en dark-first; no se inventa un tema claro sin decisión explícita.
- El ancho de línea del artículo se limita a 70–80 caracteres para lectura.

## SEO y rendimiento

- `title` único por página y `description` de 50–160 caracteres.
- `canonical` absoluta y sin parámetros de campaña.
- Open Graph con imagen absoluta y texto alternativo.
- Datos estructurados `Article`/`WebSite` cuando aportan; sin marcado inventado.
- `robots.txt` en `public/` y `sitemap.xml` generado en build; no se bloquea el sitio por accidente.
- Las imágenes tienen `width`, `height` y formato moderno; sin layout shift.
- Las fuentes se precargan; sin bloquear el render.
- Sin JS de terceros que bloquee; la analítica, si existe, es diferida y con consentimiento.

## Contenido

- Un artículo, un tema; el título no se repite en el cuerpo.
- El frontmatter cumple el esquema; `borrador` excluye del build.
- Los enlaces internos son relativos al sitio y se comprueban.
- Las citas y los bloques de código llevan lenguaje y atribución cuando aplica.
- El contenido no incluye HTML peligroso; MDX se revisa y no ejecuta código arbitrario.

## Ejemplo

Incorrecto:

```astro
---
const articulos = await getCollection('articulos')
---
<html>
  <body style="background:#000">
    {articulos.map((articulo) => <h2>{articulo.data.titulo}</h2>)}
  </body>
</html>
```

Correcto:

```astro
---
import Layout from '@/layouts/base.astro'
import { getCollection } from 'astro:content'

const articulos = (await getCollection('articulos')).filter((articulo) => !articulo.data.borrador)
---

<Layout titulo="Artículos" descripcion="Todos los artículos publicados.">
  <ul>
    {articulos.map((articulo) => (
      <li><a href={`/articulos/${articulo.id}`}>{articulo.data.titulo}</a></li>
    ))}
  </ul>
</Layout>
```

## Verificación

- [ ] Prettier, ESLint y `astro check` pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `any`, `@ts-ignore`, `console.log` ni código comentado.
- [ ] El contenido valida y los borradores no se publican.
- [ ] La interfaz usa solo tokens de Olivar y Abel autoalojada.
- [ ] Título, descripción, canonical y Open Graph están en todas las páginas.
- [ ] Sitemap, RSS, 404 y enlaces internos se generan y comprueban.
- [ ] La página se lee con JavaScript desactivado y cumple accesibilidad.

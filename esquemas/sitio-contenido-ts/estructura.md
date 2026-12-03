# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Un sitio de contenido tiene cuatro piezas separadas: las **páginas** que definen rutas, los **layouts y componentes** que pintan, el **contenido** versionado en colecciones y el **núcleo** de funciones puras (fechas, slugs, SEO). Astro impone nombres de carpeta en inglés (`pages`, `layouts`, `components`, `content`); se respetan porque son de la plataforma. Los ficheros y el contenido van en español.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ package.json
├─ pnpm-lock.yaml
├─ astro.config.mjs
├─ tsconfig.json
├─ eslint.config.js
├─ .prettierrc
├─ vitest.config.ts
├─ playwright.config.ts
├─ .env.example                    # variables públicas documentadas
├─ public/                         # se sirve tal cual: favicon, robots, manifest
├─ src/
│  ├─ pages/                       # rutas de Astro
│  │  ├─ index.astro
│  │  ├─ articulos/
│  │  │  └─ [...slug].astro
│  │  └─ rss.xml.ts
│  ├─ layouts/
│  │  └─ base.astro
│  ├─ components/
│  │  ├─ cabecera.astro
│  │  ├─ pie.astro
│  │  └─ tarjeta-articulo.astro
│  ├─ content.config.ts            # esquema de colecciones
│  ├─ content/
│  │  └─ articulos/                # Markdown/MDX con frontmatter validado
│  ├─ styles/
│  │  └─ global.css                # importa tokens y fuentes de Olivar
│  ├─ assets/                      # imágenes procesadas por astro:assets
│  └─ nucleo/                      # funciones puras: fechas, slug, SEO
├─ pruebas/
│  ├─ unidad/
│  ├─ e2e/
│  └─ apoyo/
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  └─ adr/                         # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/     # tema Olivar; se aplica al sitio
```

### Variante de documentación

Si el sitio es documentación técnica, se añade `src/content/docs/` y una ruta `src/pages/docs/[...slug].astro`. La estructura de páginas, layouts y núcleo se mantiene.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/pages/articulos/[...slug].astro` = 4) |
| Profundidad en `pruebas/` | 4 niveles |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; el contenido de una colección está exento y se agrupa por año si crece |
| Página o layout | 250 líneas |
| Componente | 250 líneas |
| Función | 40 líneas |
| Artículo | Un tema por fichero; sin límite de palabras, con resumen y fecha |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/pages/` | Rutas y endpoints estáticos | Componentes reutilizables |
| `src/layouts/` | Estructura HTML común, metadatos y navegación | Lógica de contenido |
| `src/components/` | Piezas reutilizables de interfaz | Acceso a colecciones |
| `src/content/` | Markdown/MDX versionado | Componentes con estado |
| `src/content.config.ts` | Esquema y validación de colecciones | Datos de ejemplo |
| `src/styles/` | CSS global y carga de Olivar | Colores literales nuevos |
| `src/assets/` | Imágenes que procesa Astro | Ficheros servidos tal cual |
| `src/nucleo/` | Funciones puras: fechas, slug, SEO, lectura | Componentes, DOM |
| `public/` | Favicon, robots, manifest, ficheros estáticos | Contenido editable |
| `pruebas/unidad/` | Esquema de contenido, núcleo y utilidades | Navegador real |
| `pruebas/e2e/` | Playwright y accesibilidad | Lógica duplicada |
| `scripts/` | Comprobación de enlaces, generación de índice | Código del sitio |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |

## Dirección de dependencias

- `nucleo/` no importa de `pages/`, `layouts/`, `components/` ni `content/`.
- `components/` importa de `nucleo/` y de tipos; no lee colecciones directamente salvo que sea un componente de listado explícito.
- `layouts/` importa componentes y núcleo.
- `pages/` importa layouts, componentes, núcleo y `getCollection`.
- `styles/` no importa TypeScript.
- `sistema-visual-normalizado/` no importa del proyecto: es CSS, fuentes y documentación.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de Astro

- Salida estática por defecto; si se añade SSR, se documenta y se revisa la seguridad.
- El contenido vive en colecciones con esquema validado; no se leen ficheros sueltos con `fs` en una página.
- Las rutas se generan con `getStaticPaths` y slugs estables; un cambio de slug deja redirección.
- Los componentes son `.astro`; un componente con estado interactivo es una isla y se justifica con `client:*`.
- Las imágenes pasan por `astro:assets` (`Image`, `Picture`) salvo las de `public/`, que se sirven sin transformar.
- Los metadatos (título, descripción, canonical, Open Graph) se construyen en el layout base.
- El RSS y el sitemap se generan en build; no se mantienen a mano.
- El CSS global importa `fuentes.css` y `tokens.css`; ningún componente define colores nuevos.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por `nucleo/` con un módulo por responsabilidad o por un componente con nombre de interfaz.

## Ejemplo

Correcto:

```text
src/
├─ pages/articulos/[...slug].astro
├─ layouts/base.astro
├─ components/tarjeta-articulo.astro
├─ content/articulos/primer-articulo.md
├─ styles/global.css
└─ nucleo/formatear-fecha.ts
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.ts` | Cajón de sastre |
| `src/pages/api/datos.ts` con lógica de negocio | La página no es el dominio |
| `src/components/tarjeta.astro` con `getCollection` | El componente no lee la colección |
| `src/content/articulo.md` sin frontmatter validado | El contenido no valida |
| `src/styles/colores.css` con hexadecimales nuevos | Los colores van en los tokens |
| `src/pages/blog/[...slug].astro` y `src/pages/articulos/[...slug].astro` | Dos rutas para el mismo contenido |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] El contenido valida contra `content.config.ts`.
- [ ] Las páginas no leen ficheros sueltos ni contienen lógica de dominio.
- [ ] El CSS global importa Olivar y no hay colores literales fuera de `:root`.

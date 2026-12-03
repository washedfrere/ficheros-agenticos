# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y dónde viven la configuración y los secretos. Un sitio estático se publica en el navegador de cualquiera; cada dependencia es peso, superficie y mantenimiento. Esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero lo que ya trae Astro (`astro:content`, `astro:assets`, `astro:rss`), después la biblioteca estándar del navegador y solo entonces un paquete adicional.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | `astro` y las integraciones oficiales que se usen (`@astrojs/sitemap`, `@astrojs/mdx`) |
| Desarrollo | `typescript`, `@astrojs/check`, `prettier`, `prettier-plugin-astro`, `eslint`, `eslint-plugin-astro`, `typescript-eslint`, `vitest`, `@playwright/test`, `@axe-core/playwright` |
| Hosting | Configuración de cabeceras del proveedor; no es una dependencia del proyecto |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que Astro o el navegador no lo cubren.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el peso, la licencia, el impacto en el bundle y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este documento.
4. Fijar la versión en `package.json`, actualizar `pnpm-lock.yaml` y commitear el lockfile.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Peso | ≤ 20 kB gzip en el cliente si se envía al navegador |
| Dependencias transitivas | ≤ 8 directas |
| Seguridad | `pnpm audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos o `@types` mantenidos |

## Dependencias aprobadas

| Paquete | Ámbito | Motivo |
|---|---|---|
| `astro` | Runtime y build | Generador estático y colecciones |
| `@astrojs/sitemap` | Build | Sitemap |
| `@astrojs/rss` | Build | Feed RSS |
| `@astrojs/mdx` | Build, opcional | Artículos con componentes |
| `typescript` | Desarrollo | Tipos |
| `@astrojs/check` | Desarrollo | Comprobación de `.astro` y TS |
| `prettier` + `prettier-plugin-astro` | Desarrollo | Formato |
| `eslint` + `eslint-plugin-astro` + `typescript-eslint` | Desarrollo | Lint |
| `vitest` | Desarrollo | Pruebas unitarias |
| `@playwright/test` | Desarrollo | Pruebas e2e |
| `@axe-core/playwright` | Desarrollo | Accesibilidad en e2e |

`sharp` se usa a través de `astro:assets` cuando el proyecto procesa imágenes; no se declara aparte salvo que se necesite una transformación propia.

## Sustituibles

No se instalan sin justificación: la plataforma o el tema ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `tailwindcss` | Tokens y CSS de Olivar; se puede evaluar, pero duplica el sistema |
| `bootstrap` | Componentes propios con tokens |
| Fuente desde Google Fonts | Abel autoalojada en `sistema-visual-normalizado/` |
| `moment` | `Intl.DateTimeFormat` |
| `lodash` | Métodos nativos de array y objeto |
| `jquery` | DOM nativo |
| `react` / `vue` | Astro sin isla; solo se añade una isla con justificación |
| Analítica con cookies por defecto | Analítica agregada y con consentimiento |

## Versiones y actualizaciones

- `pnpm-lock.yaml` se versiona siempre; la CI instala con `pnpm install --frozen-lockfile`.
- Las versiones se fijan con rangos compatibles; el lockfile decide la exacta.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `pnpm outdated` y `pnpm audit` se revisan antes de cada entrega.
- Node.js se fija en `.nvmrc` o en `engines`; no se asume la versión del entorno.

## Configuración

- `PUBLIC_SITIO_URL` es la URL canónica; se usa para `canonical`, Open Graph, sitemap y RSS.
- `PUBLIC_ANALITICA_ID` solo se define si hay analítica y consentimiento; si falta, no se carga nada.
- `PUBLIC_FORMULARIO_URL` apunta al endpoint del proveedor; no lleva credenciales.
- `.env.example` documenta las variables públicas con valores inocuos; `.env` está ignorado.
- Ninguna variable privada llega al cliente; un secreto no se pone en `PUBLIC_*`.
- La configuración del sitio (título, autor, redes) vive en un módulo tipado, no repartida por plantillas.

## Ejemplo

Incorrecto: añadir `moment` para formatear fechas.

```ts
import moment from 'moment'

const fecha = moment(articulo.data.fecha_publicacion).format('LL')
```

Correcto: `Intl.DateTimeFormat`.

```ts
const fecha = new Intl.DateTimeFormat('es-ES', { dateStyle: 'long' }).format(
  new Date(articulo.data.fecha_publicacion),
)
```

Incorrecto: cargar Abel desde Google Fonts.

Correcto: `@font-face` local en `fuentes.css` y el `.woff2` en `fonts/`.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `pnpm-lock.yaml` está commiteado y la instalación usa `--frozen-lockfile`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el bundle, el código ni el historial.
- [ ] El peso de una dependencia de cliente está medido o justificado.

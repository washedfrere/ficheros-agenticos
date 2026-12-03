# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y cómo se construye y publica la extensión. Una extensión se instala en el navegador de otra persona y se revisa en una tienda; cada dependencia es peso, superficie y un motivo más para el rechazo. Esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. WXT ya incluye el build, el manifiesto y la API del navegador; no se añade un framework de UI si el popup se resuelve con DOM y Olivar.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | `wxt` y sus módulos oficiales que se usen |
| Desarrollo | `typescript`, `vitest`, `jsdom`, `@webext-core/fake-browser`, `@playwright/test`, `eslint`, `typescript-eslint`, `prettier` |
| Publicación | `wxt zip` y los tokens de tienda en CI; no se instala un publicador propio |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que WXT, el navegador o la biblioteca estándar no lo cubren.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el peso, la licencia, el impacto en el manifiesto y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este documento.
4. Fijar la versión en `package.json`, actualizar `pnpm-lock.yaml` y commitear el lockfile.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Peso | ≤ 20 kB gzip en el bundle si se envía al navegador |
| Dependencias transitivas | ≤ 8 directas |
| Seguridad | `pnpm audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos o `@types` mantenidos |

## Dependencias aprobadas

| Paquete | Ámbito | Motivo |
|---|---|---|
| `wxt` | Runtime y build | Framework de extensión, manifiesto y entrypoints |
| `typescript` | Desarrollo | Tipos |
| `vitest` + `jsdom` | Desarrollo | Pruebas unitarias y DOM |
| `@webext-core/fake-browser` | Desarrollo | Doble de la API del navegador en pruebas |
| `@playwright/test` | Desarrollo | E2E con la extensión cargada |
| `eslint` + `typescript-eslint` | Desarrollo | Lint |
| `prettier` | Desarrollo | Formato |

`@webext-core/fake-browser` simula `browser.storage` y `runtime` en pruebas; no se usa en producción.

## Sustituibles

No se instalan sin justificación: WXT o el navegador ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `plasmo` / `@crxjs/vite-plugin` | WXT; cambiar de framework exige reescribir el esquema |
| `react` / `vue` | DOM y componentes propios; una isla de UI se justifica |
| `tailwindcss` | Tokens y CSS de Olivar |
| `jquery` | DOM nativo |
| `moment` | `Intl.DateTimeFormat` |
| `lodash` | Métodos nativos de array y objeto |
| `webextension-polyfill` | `browser` de WXT; no se duplica |
| `axios` | `fetch` nativo o el cliente que ya use el proyecto |

## Versiones y actualizaciones

- `pnpm-lock.yaml` se versiona siempre; la CI instala con `pnpm install --frozen-lockfile`.
- WXT se fija a una versión mayor (`>=0.20,<1`) y se actualiza con pruebas de build y e2e.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `pnpm outdated` y `pnpm audit` se revisan antes de publicar.
- Node.js se fija en `.nvmrc` o en `engines`; no se asume la versión del entorno.

## Configuración

- `wxt.config.ts` declara `manifestVersion: 3`, nombre, versión, permisos e iconos.
- Las variables `VITE_*` son públicas y se documentan en `.env.example`; no se usan para secretos.
- Los tokens de Chrome Web Store, Edge y Firefox viven en CI y se pasan a `wxt submit`; nunca en el repositorio.
- La URL de la API, si existe, se configura por entorno y se valida al arrancar.
- La versión del manifiesto coincide con `package.json`; se sube antes de publicar.

## Ejemplo

Incorrecto: añadir `react` para un popup de dos botones.

```json
{
  "dependencies": { "react": "^19.0.0", "react-dom": "^19.0.0" }
}
```

Correcto: DOM y componentes de `interfaz/` con Olivar.

```ts
const boton = document.createElement('button')
boton.type = 'button'
boton.className = 'boton'
boton.textContent = 'Guardar'
```

Incorrecto: `webextension-polyfill` junto a WXT.

Correcto: `browser` de `wxt/browser`.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `pnpm-lock.yaml` está commiteado y la instalación usa `--frozen-lockfile`.
- [ ] `.env.example` no contiene valores reales ni secretos.
- [ ] Los tokens de tienda viven en CI y no en el repositorio.
- [ ] El peso de una dependencia de runtime está medido o justificado.

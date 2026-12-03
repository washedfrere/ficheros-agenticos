# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, WXT, mensajería, almacenamiento, CSS y build. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Node.js 22 · TypeScript 5.
- Framework: WXT con Manifest V3.
- Gestor de paquetes: pnpm.
- Objetivo: Chrome/Edge MV3; Firefox con el mismo código cuando WXT lo soporte.
- Formato y lint: Prettier + ESLint + `wxt prepare`.
- Pruebas: Vitest + Playwright.
- Interfaz: popup y opciones con Olivar; contenido inyectado en Shadow DOM.

Si el proyecto cambia de framework o de navegadores, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

## Formato

Prettier es la autoridad y no se discute en revisión.

| Opción | Valor |
|---|---|
| Ancho de línea | 100 |
| Indentación | 2 espacios |
| Comillas | Simples en TS; dobles en HTML y CSS |
| Punto y coma | Sí en TS; el HTML no lleva |
| Coma final | `all` |
| Fin de línea | `LF` |
| Newline final | Sí |

El formateador se ejecuta antes de cada commit. Un cambio que solo reformatea se separa del cambio funcional. `wxt prepare` genera los tipos del manifiesto y de los auto-imports; se ejecuta antes de `tsc`.

## Imports

Cuatro grupos, separados por una línea en blanco y ordenados alfabéticamente:

1. Módulos de Node o de WXT.
2. Dependencias externas.
3. Módulos internos con alias (`@/`).
4. Relativos y estilos.

```ts
import { browser } from 'wxt/browser'

import { guardarOpciones } from '@/nucleo/almacenamiento'
import type { MensajeExtension } from '@/nucleo/mensajes'

import './popup.css'
```

- WXT auto-importa `defineBackground`, `defineContentScript`, `browser` y `storage`; el resto se importa explícitamente.
- `import type` para lo que solo se usa como tipo.
- Sin comodines (`import * as`) salvo namespaces reales.
- Sin `require`.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores y mensajería

- La extensión define `ErrorDeExtension` con un código estable y un mensaje en español.
- Prohibido `throw new Error` sin código en la lógica de negocio; se usa la base.
- `catch (error: unknown)` y estrechamiento antes de usar.
- Un mensaje se valida antes de actuar; un `payload` inválido devuelve `{ ok: false, codigo }`, no lanza al vacío.
- El receptor comprueba el origen del mensaje y no confía en el `sender` sin validar.
- El service worker captura los errores de los listeners, los registra y responde con un código; no deja promesas rechazadas sin manejar.
- Las respuestas de la API del navegador se comprueban (`runtime.lastError`) antes de continuar.

```ts
export class ErrorDeExtension extends Error {
  constructor(
    readonly codigo: string,
    mensaje: string,
  ) {
    super(mensaje)
    this.name = 'ErrorDeExtension'
  }
}
```

## Registro

- Prohibido `console.log` en producción; se usa un `registro` que respeta el nivel y solo está activo en desarrollo.
- Se registran eventos, no frases: `registro.info('opciones.guardadas', { clave })`.
- Nunca se registran tokens, datos personales ni el contenido de la página anfitriona.
- En el service worker se registra el ciclo de vida (instalación, activación, suspensión) sin ruido.
- Los errores de permisos (`runtime.lastError`) se registran con su código.

## WXT y Manifest V3

- `wxt.config.ts` declara nombre, versión, permisos, host permissions e iconos; no se edita el `manifest.json` generado.
- El service worker no usa DOM ni `localStorage`; el estado persistente va a `browser.storage`.
- El content script se ejecuta en un mundo aislado y monta su UI en un Shadow DOM; no filtra CSS al sitio.
- El popup y las opciones son páginas propias; cargan `fuentes.css` y `tokens.css` antes de sus estilos.
- Sin código remoto: Manifest V3 prohíbe `eval`, `new Function` y scripts externos; todo va en el paquete.
- Los listeners se registran de forma síncrona al arrancar el service worker; no dentro de una promesa.
- Los permisos se solicitan en el manifiesto o con `permissions.request` solo cuando la acción lo necesita.

## Almacenamiento

- `browser.storage.local` para estado de la extensión; `storage.sync` solo para preferencias pequeñas y compatibles.
- Las claves llevan prefijo y versión: `mi-ext:opciones:v1`.
- Los datos se validan al leer y al escribir; un formato antiguo se migra y se prueba.
- No se guardan tokens, credenciales ni datos personales innecesarios.
- El acceso a storage vive en `nucleo/almacenamiento.ts`; los componentes no lo llaman directamente.

## CSS y sistema visual

- El popup y las opciones importan `fuentes.css` y `tokens.css` de Olivar antes de sus estilos.
- Ningún color literal fuera de `:root`; los tonos nuevos se derivan con `color-mix()`.
- Tipografía Abel autoalojada; sin CDN.
- El content script inyecta un Shadow DOM con una copia de los tokens y estilos acotados; no usa clases globales.
- Foco visible, contraste 4,5:1, objetivos táctiles de 44 px y `prefers-reduced-motion`.
- El popup tiene un ancho máximo (por ejemplo, 360 px) y no provoca scroll horizontal.

## Build y publicación

- `pnpm build` genera la extensión para el navegador objetivo; `pnpm zip` produce el paquete de tienda.
- `pnpm check` ejecuta `wxt prepare` y `tsc --noEmit`; `pnpm lint` ejecuta ESLint.
- El paquete no incluye `src/`, pruebas, mapas de fuente ni secretos.
- Los iconos de `public/iconos/` están en 16, 32, 48 y 128 px.
- La versión del manifiesto coincide con `package.json`; se sube antes de publicar.
- Los tokens de las tiendas viven en CI; nunca en el repositorio.

## Ejemplo

Incorrecto:

```ts
export default defineContentScript({
  matches: ['<all_urls>'],
  main() {
    document.body.innerHTML = '<div id="panel">...</div>'
    const token = localStorage.getItem('token')
  },
})
```

Correcto:

```ts
export default defineContentScript({
  matches: ['https://ejemplo.com/*'],
  main() {
    const host = document.createElement('div')
    host.id = 'mi-ext-panel'
    const shadow = host.attachShadow({ mode: 'open' })
    shadow.innerHTML = '<div class="panel">...</div>'
    document.body.append(host)
  },
})
```

## Verificación

- [ ] Prettier, ESLint y `tsc` pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `any`, `@ts-ignore`, `console.log` ni código comentado.
- [ ] Los mensajes se validan y las respuestas comprueban `lastError`.
- [ ] El service worker no usa DOM; el content script usa Shadow DOM.
- [ ] Ningún color literal fuera de `:root`; Abel autoalojada.
- [ ] `pnpm build` y `pnpm zip` generan un paquete sin pruebas ni secretos.

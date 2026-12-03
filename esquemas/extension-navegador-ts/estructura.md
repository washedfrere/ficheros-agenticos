# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Una extensión tiene cuatro piezas separadas: los **entrypoints** que el navegador carga (background, content, popup, options), la **interfaz** que pinta el popup y las opciones, el **núcleo** de funciones puras y tipos, y los **estilos** de Olivar. WXT impone `entrypoints/` y un `wxt.config.ts`; se respetan como nombres de plataforma. El resto se escribe en español.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ package.json
├─ pnpm-lock.yaml
├─ wxt.config.ts                   # manifiesto, permisos y build
├─ tsconfig.json
├─ eslint.config.js
├─ .prettierrc
├─ .env.example                    # variables públicas del build
├─ public/
│  └─ iconos/                      # iconos de la extensión y de la tienda
├─ src/
│  ├─ entrypoints/                 # nombres de plataforma WXT
│  │  ├─ background.ts             # service worker
│  │  ├─ content.ts                # content script
│  │  ├─ popup/
│  │  │  ├─ index.html
│  │  │  ├─ main.ts
│  │  │  └─ popup.css
│  │  └─ options/
│  │     ├─ index.html
│  │     └─ main.ts
│  ├─ interfaz/                    # componentes de popup y opciones
│  ├─ nucleo/                      # funciones puras, tipos y mensajería
│  │  ├─ tipos.ts
│  │  ├─ mensajes.ts
│  │  └─ almacenamiento.ts
│  ├─ estilos/                     # CSS compartido y Shadow DOM
│  └─ assets/                      # imágenes procesadas por el build
├─ pruebas/
│  ├─ unidad/
│  ├─ e2e/
│  └─ apoyo/
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  └─ adr/                         # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/     # tema Olivar; se aplica al popup
```

### Variante solo con content script

Si la extensión no tiene popup, se eliminan `entrypoints/popup/` e `interfaz/`; el content script inyecta su UI en Shadow DOM y las opciones siguen siendo opcionales. El núcleo y los estilos se mantienen.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/entrypoints/popup/main.ts` = 4) |
| Profundidad en `pruebas/` | 4 niveles |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `background.ts` | 250 líneas; listeners y orquestación |
| `content.ts` | 250 líneas; inyección y mensajería |
| `popup/main.ts` u `options/main.ts` | 150 líneas; composición |
| `wxt.config.ts` | 120 líneas; manifiesto y build |
| Función | 40 líneas |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/entrypoints/background.ts` | Service worker, listeners y orquestación | DOM, componentes |
| `src/entrypoints/content.ts` | Inyección aislada y mensajería con el background | Lógica de popup |
| `src/entrypoints/popup/` | Página y composición del popup | Servicio de datos |
| `src/entrypoints/options/` | Página de opciones | Lógica duplicada del popup |
| `src/interfaz/` | Componentes de UI y estados de vista | Acceso directo a `browser.storage` |
| `src/nucleo/` | Tipos, mensajes y funciones puras | DOM, `browser` |
| `src/estilos/` | CSS global, tokens y Shadow DOM | Colores literales nuevos |
| `src/assets/` | Imágenes del popup | Iconos de tienda |
| `public/iconos/` | Iconos de la extensión | Código |
| `pruebas/unidad/` | Núcleo, mensajes y almacenamiento | Navegador real |
| `pruebas/e2e/` | Extensión cargada en Chromium | Lógica duplicada |
| `scripts/` | Empaquetado y comprobaciones | Código de la extensión |

## Dirección de dependencias

- `nucleo/` no importa de `entrypoints/`, `interfaz/` ni `estilos/`.
- `interfaz/` importa de `nucleo/` y de estilos; no accede a `browser` directamente salvo un adaptador explícito.
- `entrypoints/popup/` y `options/` importan de `interfaz/` y `nucleo/`.
- `entrypoints/background.ts` importa de `nucleo/` y de `nucleo/mensajes`; no importa componentes.
- `entrypoints/content.ts` importa de `nucleo/` y de estilos de Shadow DOM; no importa el popup.
- `wxt.config.ts` no importa código de `src/`.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de Manifest V3

- El **service worker** no tiene DOM ni `window`; no usa `localStorage` ni `document`.
- Los **content scripts** corren en un mundo aislado; inyectan UI en Shadow DOM y no filtran CSS al sitio.
- El **popup** y las **opciones** son páginas propias; pueden usar DOM, CSS y Olivar.
- La **mensajería** es tipada: cada mensaje tiene un `tipo` y un `payload` validado; el receptor comprueba el origen.
- **Permisos mínimos:** `storage` solo si se guarda estado; `activeTab` o host permissions solo para los dominios que se usan; nada de `<all_urls>` sin justificación.
- **Sin código remoto:** Manifest V3 prohíbe `eval` y scripts externos; todo el código va en el paquete.
- **Sin `innerHTML` con datos de la página:** se usa `textContent` o se sanea; el contenido inyectado no confía en el DOM anfitrión.
- **Ciclo de vida:** el service worker se suspende; el estado persistente va a `browser.storage` y se rehidrata al arrancar.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por `nucleo/` con un módulo por responsabilidad o por `interfaz/` con un componente con nombre.

WXT puede auto-importar desde `utils/` y `composables/`; no se usan esas carpetas para evitar magia y dependencias implícitas.

## Ejemplo

Correcto:

```text
src/
├─ entrypoints/background.ts
├─ entrypoints/content.ts
├─ entrypoints/popup/index.html
├─ entrypoints/popup/main.ts
├─ interfaz/boton-guardar.ts
├─ nucleo/mensajes.ts
└─ estilos/global.css
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.ts` | Cajón de sastre |
| `src/entrypoints/background.ts` con `document` | El service worker no tiene DOM |
| `src/entrypoints/content.ts` importando el popup | El content no conoce el popup |
| `src/nucleo/mensajes.ts` con `browser.storage` | El núcleo no toca la API del navegador |
| `public/` con código TypeScript | `public` se sirve tal cual |
| `wxt.config.ts` con `<all_urls>` sin motivo | Permiso excesivo |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] El background no usa DOM; el content no importa el popup.
- [ ] Los mensajes tienen tipo y validación.
- [ ] Los permisos son mínimos y están justificados.

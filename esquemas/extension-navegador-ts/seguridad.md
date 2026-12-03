# Seguridad

Qué decide: qué permisos pide la extensión, qué hace con el contenido de las páginas y qué datos guarda. Una extensión corre dentro del navegador de otra persona y puede leer páginas ajenas; cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Iconos, textos de la interfaz, documentación | Sin restricción |
| Interno | Preferencias, estado de la UI, versión | Acceso de la extensión |
| Personal | Historial de páginas, correo, texto seleccionado | Minimizar, no registrar y definir retención |
| Sensible | Credenciales, tokens, datos de pago o salud | No se guardan ni se envían salvo necesidad y cifrado |

Ante la duda, se trata como sensible.

## Principios

1. **Permisos mínimos:** solo los que la función necesita, sobre los dominios que usa.
2. **Aislamiento:** el content script no confía en el DOM anfitrión; el popup no confía en el content.
3. **Sin código remoto:** Manifest V3 prohíbe `eval`, `new Function` y scripts externos.
4. **No exponer:** nada sensible en logs, mensajes, `storage` ni nombres de recurso.
5. **Caducar:** el estado temporal se borra; los datos personales tienen retención.

## Permisos y host permissions

- `storage` solo si se guarda estado; si no, no se declara.
- `activeTab` o host permissions concretas (`https://ejemplo.com/*`) en lugar de `<all_urls>`.
- `scripting` solo si se inyecta código bajo demanda; el content script declarativo no lo necesita.
- `tabs` solo si se leen URLs o títulos; si no, `activeTab` basta.
- `webRequest` se evita; si se necesita, se justifica y se limita.
- Los permisos opcionales se solicitan en el momento de la acción, con explicación.
- Cada permiso tiene una línea en el README del proyecto que dice para qué se usa.

## Content scripts y DOM

- El content script corre en un mundo aislado, pero comparte DOM con la página; no se confía en `window` ni en variables globales de la página.
- La UI se monta en un Shadow DOM con `mode: 'open'` y un host con nombre único; no se inyectan estilos globales.
- Prohibido `innerHTML` con datos de la página o del usuario; se usa `textContent`, `createElement` o un saneador.
- Prohibido `eval`, `new Function` y `setTimeout` con cadena.
- Los `postMessage` entre página y extensión validan `origin` y forma del mensaje; no se acepta cualquier evento.
- El content script no lee cookies, `localStorage` de la página ni formularios sin una función explícita.
- Los datos de la página se envían al background con el mínimo necesario y se tipan.

## Mensajería

- Cada mensaje tiene `tipo` y `payload`; el receptor valida la forma y rechaza lo desconocido.
- Se comprueba `sender.id` y, cuando aplique, `sender.origin`; no se acepta un mensaje de otro origen.
- Una respuesta es `{ ok: true, datos }` o `{ ok: false, codigo }`; no se devuelven trazas.
- No se envían credenciales ni datos personales completos entre entrypoints.
- El service worker no confía en el contenido de un mensaje para ejecutar código o abrir URLs arbitrarias.

## Almacenamiento y secretos

- No se guardan tokens de sesión, contraseñas ni claves de API en `storage`; si hace falta un token, se obtiene en el momento y se guarda solo si es imprescindible, con cifrado del navegador y caducidad.
- Los datos personales se minimizan; el historial de páginas no se guarda por defecto.
- `storage.sync` solo para preferencias pequeñas; no para datos sensibles.
- Las claves llevan prefijo y versión; una migración borra o transforma el formato antiguo.
- La extensión no envía datos a un servidor sin consentimiento y política de privacidad.

## Cadena de suministro y tienda

- `pnpm-lock.yaml` se versiona; la CI instala con `--frozen-lockfile`.
- `pnpm audit` sin vulnerabilidades altas ni críticas antes de publicar.
- Las dependencias nuevas se revisan; los scripts de `postinstall` se miran antes de aceptar.
- El paquete de tienda no incluye `src/`, pruebas, mapas de fuente ni secretos.
- Los tokens de Chrome Web Store, Edge y Firefox viven en CI; nunca en el repositorio.
- La política de privacidad describe qué se recoge, para qué y cuánto se conserva.
- La descripción de la tienda no promete funciones que la extensión no tiene.

## Ejemplo ligero: inyectar un panel

Incorrecto:

```ts
const titulo = document.querySelector('h1')?.innerHTML ?? ''
const host = document.createElement('div')
host.innerHTML = `<div class="panel">${titulo}</div>`
document.body.append(host)
```

Correcto:

```ts
const host = document.createElement('div')
host.id = 'mi-ext-panel'
const shadow = host.attachShadow({ mode: 'open' })
const panel = document.createElement('div')
panel.className = 'panel'
panel.textContent = 'Panel de la extensión'
shadow.append(panel)
document.body.append(host)
```

| Mal | Bien |
|---|---|
| `<all_urls>` sin motivo | Host permissions concretas |
| `innerHTML` con texto de la página | `textContent` o saneado |
| `eval` o `new Function` | Código empaquetado |
| Token en `storage.local` | Token efímero o cifrado con caducidad |
| Mensaje sin validar | Unión tipada validada |
| Datos al servidor sin aviso | Consentimiento y política |

## Incidentes

1. Contener: retirar la versión de la tienda y revocar tokens.
2. Evaluar: qué dominios, qué datos y durante cuánto tiempo.
3. Notificar según la normativa aplicable.
4. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] Los permisos son mínimos y cada uno está justificado en el README.
- [ ] El content script usa Shadow DOM y no inyecta estilos globales.
- [ ] No hay `innerHTML` con datos ajenos, `eval` ni `new Function`.
- [ ] Los mensajes validan tipo, payload y origen.
- [ ] No se guardan tokens o datos personales sin necesidad, cifrado y caducidad.
- [ ] El paquete de tienda no contiene secretos, pruebas ni mapas de fuente.
- [ ] La política de privacidad coincide con lo que hace la extensión.

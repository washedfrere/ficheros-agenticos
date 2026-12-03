# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; en una extensión, además, el tipo de mensaje y la clave de almacenamiento son contratos entre entrypoints.

## Idioma

- Identificadores, módulos, mensajes, textos y documentación: **español**.
- Nombres de WXT, Manifest V3 y la API del navegador conservan su forma original: `entrypoints`, `background`, `content`, `popup`, `options`, `storage`, `activeTab`, `runtime`.
- Prohibido mezclar idiomas en un mismo identificador: `get_opciones`, `opciones_list` y `fetchOpciones` son incorrectos.
- Sin tildes ni `ñ` en identificadores ni rutas: `anio`, `numero`, `senal`, `diseno`. En los textos visibles, ortografía completa.

## Ficheros y carpetas

- `kebab-case` para módulos TypeScript y CSS: `guardar-opciones.ts`, `boton-guardar.css`.
- WXT exige `src/entrypoints/`, `background.ts`, `content.ts`, `popup/` y `options/`; son nombres de plataforma y no se traducen.
- Un componente de interfaz por fichero en `src/interfaz/`.
- Un mensaje por tipo en `src/nucleo/mensajes.ts`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `src/entrypoints/background.ts` | Service worker |
| `src/entrypoints/content.ts` | Content script |
| `src/entrypoints/popup/main.ts` | Composición del popup |
| `src/entrypoints/options/main.ts` | Composición de opciones |
| `src/nucleo/mensajes.ts` | Tipos y validación de mensajes |
| `src/nucleo/almacenamiento.ts` | Acceso tipado a `storage` |
| `src/interfaz/<componente>.ts` | Componente de UI |
| `src/estilos/<nombre>.css` | Estilos |
| `prueba_<modulo>.ts` | Pruebas del módulo, en `pruebas/` |
| `*.spec.ts` | Pruebas e2e de Playwright |

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `camelCase`, sustantivo | `totalPestanas` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_REINTENTOS` |
| Función | `camelCase`, verbo | `guardarOpciones` |
| Booleano | `es` / `hay` / `tiene` / `puede` | `esVisible`, `hayCambios` |
| Clase o tipo | `PascalCase` | `OpcionesExtension` |
| Interfaz de mensaje | `PascalCase` + `Mensaje` | `MensajeGuardar` |
| Unión de mensajes | `PascalCase` + `Mensaje` | `MensajeExtension` |
| Clave de storage | `kebab-case`, con prefijo | `mi-ext:opciones` |
| Tipo de mensaje | `recurso:accion` | `opciones:guardar` |
| Variable de entorno | `VITE_` + `UPPER_SNAKE` | `VITE_API_URL` |
| Clase CSS | `kebab-case` | `panel-opciones` |
| Permiso | nombre de MV3 en inglés | `storage`, `activeTab` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `json`, `http`, `css`, `html`, `mv3`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res`, `ui` están prohibidas; se escribe `interfaz`.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `noVisible`; `esValido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `cargarOpciones`, no `hacerFetch`.
- Singular para un elemento, plural para una colección: `opcion` / `opciones`; `pestana` / `pestanas`.
- La unidad va en el nombre cuando no es obvia: `tiempoMs`, `tamanoBytes`, `precioCentimos`.
- Prefijos húngaros prohibidos: `strNombre`, `listaOpciones`, `objMensaje`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases y tipos, solo la primera letra del acrónimo: `ClienteHttp`, `UrlBase`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.

## Mensajes y almacenamiento

- Cada mensaje es una unión discriminada con `tipo` y `payload`: `{ tipo: "opciones:guardar", payload: ... }`.
- El `tipo` usa `recurso:accion` en minúsculas y sin tildes: `opciones:guardar`, `panel:abrir`, `estado:leer`.
- El receptor valida el `payload` antes de usarlo; no confía en el emisor.
- La respuesta también es tipada: `{ ok: true, datos }` o `{ ok: false, codigo }`.
- Las claves de `storage` llevan prefijo del producto y versión si el formato puede cambiar: `mi-ext:opciones:v1`.
- No se guardan objetos con clases ni funciones; solo JSON serializable.
- Los cambios de forma de los datos guardados incluyen migración y prueba.

## Interfaz

- Los componentes de `interfaz/` reciben estado y callbacks; no leen `storage` directamente.
- Los textos visibles van en español, en caja de frase y sin punto final en botones: «Guardar», «Cancelar».
- Las clases CSS usan `kebab-case` y tokens de Olivar; no se inventan colores.
- El content script inyecta UI en Shadow DOM con un host con nombre `mi-ext-panel`; no usa IDs globales que colisionen.
- Los iconos de la extensión viven en `public/iconos/` y tienen tamaños 16, 32, 48 y 128.

## Glosario

| Término | Definición |
|---|---|
| `entrypoint` | Punto de entrada que WXT convierte en parte del manifiesto |
| `service worker` | Background de MV3, sin DOM y con ciclo de vida corto |
| `content script` | Script que corre en una página, en un mundo aislado |
| `mensaje` | Comunicación tipada entre entrypoints |
| `permiso` | Capacidad declarada en el manifiesto |

## Pruebas

- Ficheros `prueba_<modulo>.ts` en `pruebas/unidad/`.
- E2E `*.spec.ts` en `pruebas/e2e/`.
- Sin nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de mensajes usan la unión tipada, no cadenas sueltas.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `guardarOpciones` | `saveOptions` | Idioma |
| `MensajeGuardar` | `Msg` | Abreviatura |
| `opciones:guardar` | `guardar` | Falta recurso |
| `mi-ext:opciones:v1` | `options` | Falta prefijo y versión |
| `esVisible` | `visible` | Booleano sin prefijo |
| `panel-opciones` | `panelOpciones` | Clase CSS |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Ficheros en `kebab-case`; entrypoints de WXT en su nombre de plataforma.
- [ ] Mensajes con `tipo` y `payload` tipados; claves de storage con prefijo.
- [ ] Los componentes no leen `storage` directamente.
- [ ] Cada término de dominio nuevo está en el glosario.

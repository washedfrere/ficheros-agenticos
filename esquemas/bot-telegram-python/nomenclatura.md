# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; en un bot, además, el comando y el `callback_data` son parte del contrato con Telegram.

## Idioma

- Identificadores, módulos, comandos, textos y documentación: **español**.
- Nombres de Telegram, PTB y la biblioteca estándar conservan su forma original: `Update`, `ContextTypes`, `Application`, `callback_data`, `chat_id`, `update_id`.
- Prohibido mezclar idiomas en un mismo identificador: `get_usuario`, `usuario_list` y `fetch_datos` son incorrectos.
- Sin tildes ni `ñ` en identificadores, comandos ni rutas: `anio`, `numero`, `senal`, `diseno`. En los textos visibles, ortografía completa.

## Ficheros y carpetas

- `snake_case`, minúsculas, sin espacios: `registrar_usuario.py`, `formatear_fecha.py`.
- El paquete usa el nombre del producto en `snake_case`: `mi_bot/`.
- Un tipo de evento por módulo en `manejadores/`: `comandos.py`, `mensajes.py`, `callbacks.py`.
- Un flujo por módulo en `conversaciones/`: `alta.py`, `configuracion.py`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `__main__.py` | Arranque, configuración y polling/webhook |
| `bot.py` | `Application`, registro y error handler |
| `manejadores/comandos.py` | Comandos `/...` |
| `manejadores/mensajes.py` | Texto libre |
| `manejadores/callbacks.py` | Botones en línea |
| `conversaciones/<flujo>.py` | Un `ConversationHandler` |
| `dominio/modelos.py` | `dataclass` y tipos |
| `dominio/reglas.py` | Reglas puras |
| `dominio/puertos.py` | Protocolos que implementa infraestructura |
| `infraestructura/persistencia/sqlite.py` | Repositorios SQLite |
| `recursos/textos.py` | Textos visibles, sin lógica |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `snake_case`, sustantivo | `total_usuarios` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_MENSAJE` |
| Función | `snake_case`, verbo | `registrar_usuario` |
| Handler | `manejar_` + evento | `manejar_start`, `manejar_mensaje` |
| Booleano | `es_` / `hay_` / `tiene_` / `puede_` | `es_admin`, `hay_error` |
| Clase de dominio | `PascalCase`, sustantivo | `Usuario` |
| Estado de conversación | `UPPER_SNAKE_CASE` | `ESPERANDO_CORREO` |
| Repositorio | `PascalCase` + `Repositorio` | `RepositorioUsuarios` |
| Comando | `/` + minúsculas, sin tildes | `/start`, `/ayuda` |
| `callback_data` | `recurso:accion` | `alta:confirmar` |
| Variable de entorno | `UPPER_SNAKE` con prefijo | `BOT_TOKEN` |
| Tabla SQLite | plural, `snake_case` | `usuarios`, `actualizaciones` |
| Código de error | `recurso.motivo` | `usuario.no_registrado` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `json`, `sql`, `bot`, `chat`, `ttl`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res`, `ctx` están prohibidas; se escribe `contexto`.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_valido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `cargar_usuarios`, no `hacer_select`.
- Singular para un elemento, plural para una colección: `usuario` / `usuarios`; `mensaje` / `mensajes`.
- La unidad va en el nombre cuando no es obvia: `tiempo_ms`, `tamano_bytes`, `precio_centimos`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_usuarios`, `obj_usuario`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases, solo la primera letra del acrónimo: `ClienteHttp`, `UrlBase`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.

## Comandos, botones y textos

- Los comandos van en minúsculas, sin tildes y en español: `/start`, `/ayuda`, `/configurar`.
- Los comandos de administración no se anuncian a todos; se comprueban por `chat_id` o rol.
- El `callback_data` es corto, estable y con espacio de nombres: `alta:confirmar`, `alta:cancelar`, `menu:ayuda`.
- El `callback_data` no lleva datos personales ni identificadores largos; máximo 64 bytes.
- Los textos visibles van en español, en caja de frase y sin punto final en botones: «Guardar», «Cancelar», «Añadir».
- Los mensajes de error explican qué hacer, no solo qué falló: «No se ha podido guardar. Inténtalo de nuevo.»
- Los textos viven en `recursos/textos.py`; los handlers no los escriben en línea.
- El texto del usuario se escapa antes de interpolarlo en HTML o MarkdownV2.

## Glosario

| Término | Definición |
|---|---|
| `update` | Evento que Telegram envía al bot |
| `handler` | Función que procesa un tipo de update |
| `conversación` | Flujo con estados que comparte un `ConversationHandler` |
| `callback` | Pulsación de un botón en línea |
| `chat_id` | Identificador del chat; no es el identificador del usuario |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `async def prueba_<comportamiento>(...)` cuando el handler es asíncrono.
- Sin nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de handler usan `Update.de_json` y un `contexto` simulado; no llaman a Telegram.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `manejar_start` | `startHandler` | Idioma y formato |
| `registrar_usuario` | `createUsuario` | Idioma |
| `ESPERANDO_CORREO` | `state1` | Estado sin nombre |
| `alta:confirmar` | `confirm` | Falta espacio de nombres |
| `RepositorioUsuarios` | `UsuarioRepoImpl` | Sufijo y abreviatura |
| `/ayuda` | `/Help` | Idioma y formato |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Módulos y carpetas en `snake_case`; handlers con `manejar_`.
- [ ] Comandos en minúsculas y sin tildes; `callback_data` con espacio de nombres.
- [ ] Clases sin prefijo `I` ni sufijos `Impl`, `Manager` o `Helper`.
- [ ] Cada término de dominio nuevo está en el glosario.

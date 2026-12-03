# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Un bot tiene cuatro piezas separadas: los **manejadores** que reciben eventos de Telegram, la **aplicación** que orquesta casos de uso, el **dominio** que decide y la **infraestructura** que persiste y habla con servicios. `python-telegram-bot` vive en `bot.py`, `manejadores/` y `conversaciones/`; la base de datos, en `infraestructura/`; el dominio no conoce Telegram.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ pyproject.toml
├─ uv.lock
├─ .env.example                    # nombres y valores inocuos, sin secretos
├─ Dockerfile                      # si se despliega en contenedor
├─ src/
│  └─ <paquete>/
│     ├─ __init__.py
│     ├─ __main__.py               # arranque: polling o webhook
│     ├─ bot.py                    # Application, registro y error handler
│     ├─ configuracion.py          # entorno validado
│     ├─ manejadores/
│     │  ├─ comandos.py            # /start, /ayuda, /configurar
│     │  ├─ mensajes.py            # texto libre
│     │  ├─ callbacks.py           # botones en línea
│     │  └─ errores.py             # errores de Telegram y del dominio
│     ├─ conversaciones/           # ConversationHandler por flujo
│     ├─ dominio/
│     │  ├─ modelos.py             # dataclasses y tipos
│     │  ├─ reglas.py              # reglas puras
│     │  └─ puertos.py             # Protocolos que implementa infraestructura
│     ├─ aplicacion/
│     │  └─ casos_uso/             # orquestación; sin PTB ni sqlite3
│     ├─ infraestructura/
│     │  ├─ persistencia/sqlite.py # repositorios y migraciones
│     │  └─ externos/              # APIs de terceros
│     ├─ comun/                    # utilidades puras sin dominio
│     └─ recursos/
│        └─ textos.py              # textos visibles, sin lógica
├─ migraciones/
│  └─ 0001-inicial.sql             # una migración por cambio
├─ pruebas/
│  ├─ unidad/
│  ├─ integracion/
│  └─ apoyo/
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  └─ adr/                         # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/     # copia de referencia; no se aplica
```

### Variante sin persistencia

Si el bot no guarda estado, se eliminan `infraestructura/persistencia/` y `migraciones/`; los casos de uso reciben un puerto en memoria. La idempotencia de `update_id` se mantiene en memoria solo si el proceso no se reinicia; si se reinicia, se necesita persistencia.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/paquete/manejadores/x.py` = 4) |
| Profundidad en `pruebas/` | 5 niveles, para replicar la estructura |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `bot.py` | 120 líneas; Application, registro y error handler |
| `manejadores/<tipo>.py` | 250 líneas; un tipo de evento por módulo |
| Handler individual | 40 líneas; si crece, se extrae un caso de uso |
| `conversaciones/<flujo>.py` | 250 líneas; un flujo por módulo |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/<paquete>/__main__.py` | Arranque, configuración, migraciones y polling/webhook | Lógica de negocio |
| `src/<paquete>/bot.py` | `Application`, registro de handlers y error handler | Reglas de dominio |
| `src/<paquete>/manejadores/` | Adaptadores de Telegram: comandos, mensajes, callbacks | SQL, reglas de negocio |
| `src/<paquete>/conversaciones/` | Flujos con `ConversationHandler` | Persistencia directa |
| `src/<paquete>/dominio/` | Modelos, reglas y puertos; Python puro | PTB, `sqlite3`, red |
| `src/<paquete>/aplicacion/` | Casos de uso y orquestación | PTB, SQL |
| `src/<paquete>/infraestructura/` | SQLite, APIs externas | Handlers |
| `src/<paquete>/recursos/` | Textos visibles y plantillas | Lógica |
| `migraciones/` | SQL versionado por `PRAGMA user_version` | Datos de prueba |
| `pruebas/unidad/` | Dominio, casos de uso y handlers con dobles | Telegram real |
| `pruebas/integracion/` | SQLite temporal, migraciones y flujos | Lógica duplicada |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |

## Dirección de dependencias

- `comun/` no importa de ninguna otra carpeta del proyecto.
- `dominio/` importa de `comun/` y de la biblioteca estándar; nunca de `manejadores/`, `aplicacion/`, `infraestructura/` ni `bot.py`.
- `aplicacion/` importa de `dominio/` (incluidos sus puertos); no conoce PTB ni `sqlite3`.
- `infraestructura/` implementa los puertos; no importa `manejadores/`.
- `manejadores/` y `conversaciones/` importan de `aplicacion/`, `dominio/` y `recursos/`; no ejecutan SQL.
- `bot.py` compone la `Application`, registra handlers y traduce errores.
- `__main__.py` compone configuración, infraestructura y `Application`.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de Telegram

- **Idempotencia:** cada `update_id` se registra antes de procesar; si ya existe, se ignora. Telegram reintenta actualizaciones y el bot no debe duplicar efectos.
- **Handlers finos:** leen el `Update`, validan lo mínimo, llaman al caso de uso y responden; no contienen reglas de negocio.
- **Un `ConversationHandler` por flujo:** el estado en memoria se usa para flujos cortos; si el flujo debe sobrevivir a un reinicio, el estado se guarda en SQLite.
- **Sin bloqueo:** los handlers son `async`; la base de datos síncrona se ejecuta con `asyncio.to_thread`; las llamadas HTTP usan un cliente asíncrono.
- **Un mensaje, un límite:** Telegram limita a 4096 caracteres; los textos largos se dividen o se envían como documento.
- **Formato seguro:** HTML o MarkdownV2 con escape; el texto del usuario nunca se interpola sin escapar.
- **Errores:** el error handler registra, avisa al usuario con un mensaje genérico y no deja el flujo a medias.
- **Webhook:** en producción se usa HTTPS, ruta secreta y `secret_token`; en desarrollo, long polling.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por una carpeta con nombre de dominio (`dominio/suscripciones/`) o por un módulo con nombre de acción (`formatear_fecha.py`).

`comun/` es la única excepción y tiene límites: solo funciones puras, cada módulo nombrado por lo que hace y como máximo cinco ficheros. Si crece, se convierte en dominio.

## Ejemplo

Correcto:

```text
src/mi_bot/
├─ __main__.py
├─ bot.py
├─ manejadores/comandos.py
├─ conversaciones/alta.py
├─ dominio/reglas.py
├─ aplicacion/casos_uso/registrar_usuario.py
└─ infraestructura/persistencia/sqlite.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/mi_bot/dominio/telegram.py` | PTB dentro del dominio |
| `src/mi_bot/manejadores/comandos.py` con `sqlite3` | El handler no ejecuta SQL |
| `src/mi_bot/bot.py` con la lógica de alta | `bot.py` solo compone |
| `src/mi_bot/conversaciones/alta.py` con reglas de negocio | El flujo orquesta, no decide |
| `migraciones/` con dos cambios en un fichero | Una migración por cambio |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] `bot.py` no supera 120 líneas y no contiene reglas de negocio.
- [ ] Los handlers no ejecutan SQL y el dominio no conoce PTB.
- [ ] Cada `update_id` se registra para evitar duplicados.

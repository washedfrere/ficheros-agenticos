# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, registro, asincronía, PTB, SQLite y despliegue. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.13.
- Librería: `python-telegram-bot` (PTB) v21+.
- Persistencia: SQLite con `sqlite3` y migraciones SQL.
- Ejecución: long polling en desarrollo; webhook en producción.
- Empaquetado: `uv` + `hatchling`.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest + pytest-asyncio.
- Interfaz: chat de Telegram; sin UI gráfica. La copia visual es de referencia y no se aplica.

Si el proyecto usa otra librería o base de datos, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

## Formato

Ruff es la autoridad y no se discute en revisión.

| Opción | Valor |
|---|---|
| Ancho de línea | 100 |
| Indentación | 4 espacios |
| Comillas | Dobles |
| Fin de línea | `LF` |
| Newline final | Sí |
| Target | `py313` |
| Reglas | `E`, `F`, `I`, `UP`, `B`, `SIM`, `ARG`, `C4`, `PTH`, `RUF`, `C901` |

El formateador se ejecuta antes de cada commit. Un cambio que solo reformatea se separa del cambio funcional. `mypy` se ejecuta sobre `src/` en modo estricto.

## Imports

Cuatro grupos, separados por una línea en blanco y ordenados por Ruff (isort):

1. Biblioteca estándar.
2. Dependencias externas.
3. Módulos del proyecto (`manejadores`, `aplicacion`, `dominio`, `infraestructura`, `comun`).
4. Relativos del propio paquete.

```python
import asyncio
from dataclasses import dataclass

from telegram import Update
from telegram.ext import ContextTypes

from aplicacion.casos_uso.registrar_usuario import registrar_usuario
from infraestructura.persistencia.sqlite import RepositorioUsuarios
from recursos.textos import BIENVENIDA

from .errores import responder_error
```

- Imports absolutos desde `src/`; relativos solo dentro del mismo paquete y a un nivel.
- Sin comodines (`from x import *`).
- Sin imports dentro de funciones salvo carga diferida justificada, con comentario.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores

- Se lanza `ErrorDeDominio` con un código estable y un mensaje en español.
- Prohibido `raise Exception`, `raise "error"` o errores sin mensaje.
- `except` específico y `raise ... from error` para conservar la causa.
- Prohibido el `except` desnudo y el `except Exception: pass`.
- El handler de errores de PTB registra la traza y responde al chat con un mensaje genérico; no filtra detalles.
- Un error en un handler no debe dejar la conversación a medias: se cancela el flujo o se vuelve al estado anterior.
- Los errores de Telegram (`BadRequest`, `Forbidden`, `RetryAfter`) se tratan por separado; `RetryAfter` espera lo indicado antes de reintentar.

```python
class ErrorDeDominio(Exception):
    """Error de negocio con código estable."""

    def __init__(self, codigo: str, mensaje: str) -> None:
        super().__init__(mensaje)
        self.codigo = codigo
```

## Registro

- Prohibido `print`; se usa `logging` con formato JSON en una línea.
- Se registra `update_id`, `chat_id`, tipo de evento, resultado y duración; nunca el texto del mensaje ni datos personales.
- El token, el `secret_token` del webhook y las claves nunca se registran.
- Niveles: `DEBUG` en desarrollo, `INFO` para flujo, `WARNING` para lo recuperable, `ERROR` para lo que requiere atención.
- Se registran eventos, no frases: `registro.info("usuario.registrado", usuario_id=usuario.id)`.
- El `chat_id` se considera dato interno: se registra solo si hace falta para depurar y no se publica.

## Asincronía

- Todos los handlers son `async`; no se bloquea el bucle de eventos.
- SQLite es síncrono: se ejecuta con `asyncio.to_thread`, nunca directamente en el handler.
- Las llamadas HTTP externas usan un cliente asíncrono con timeout.
- Prohibido `time.sleep`; se usa `asyncio.sleep`.
- Las tareas de fondo se crean con `asyncio.create_task` y se guardan para poder cancelarlas al cerrar.
- El cierre ordenado cancela tareas, cierra el cliente HTTP y la conexión de SQLite.

## PTB

- `Application.builder().token(...).build()` en `bot.py`; el token viene de configuración, nunca del código.
- Un módulo de handlers por tipo de evento; `bot.py` solo registra.
- `CommandHandler`, `MessageHandler`, `CallbackQueryHandler` y `ConversationHandler` con nombres claros.
- Los filtros se declaran explícitamente; no se procesa todo el tráfico por defecto.
- El `callback_data` se valida contra una lista de acciones conocidas antes de actuar.
- La idempotencia se implementa en un wrapper que registra `update_id` y descarta duplicados antes del handler.
- `parse_mode` HTML con escape del texto del usuario; nunca MarkdownV2 sin escapar.
- Los mensajes largos se dividen por debajo de 4096 caracteres o se envían como documento.

## SQLite

- Una conexión por hilo o una conexión corta por operación; `check_same_thread=False` solo con acceso serializado.
- `PRAGMA journal_mode=WAL`, `PRAGMA busy_timeout=5000` y `PRAGMA foreign_keys=ON` al abrir.
- Consultas parametrizadas; prohibido concatenar SQL con entrada del usuario.
- Transacciones explícitas para las operaciones que tocan varias tablas.
- Migraciones versionadas con `PRAGMA user_version`; una migración por cambio.
- La base de datos vive en `BOT_RUTA_BASE_DATOS`; en producción, en un volumen con permisos `0600`.

## Despliegue

- Desarrollo: long polling con `Application.run_polling`.
- Producción: webhook con HTTPS, ruta secreta y `secret_token`; el puerto se expone solo detrás del proxy.
- El proceso se ejecuta con un usuario sin privilegios y se reinicia con systemd o el orquestador.
- El `Dockerfile` no incluye el token ni la base de datos; se montan como secreto y volumen.
- Los logs van a `stdout` del contenedor o a un fichero con rotación.

## Interfaz

No aplica. El esquema no genera UI gráfica; la interfaz es el chat. La copia de `sistema-visual-normalizado/` es solo una referencia de marca para documentación o una futura web.

## Ejemplo

Incorrecto:

```python
def manejar_start(update, contexto):
    with sqlite3.connect("bot.db") as conexion:
        conexion.execute(f"INSERT INTO usuarios VALUES ('{update.effective_user.id}')")
    print("ok")
    update.message.reply_text("Hola")
```

Correcto:

```python
async def manejar_start(update: Update, contexto: ContextTypes.DEFAULT_TYPE) -> None:
    """Registra al usuario y muestra la bienvenida."""
    usuario = update.effective_user
    if usuario is None or update.effective_message is None:
        return
    await contexto.bot.send_message(chat_id=update.effective_chat.id, text=BIENVENIDA)
```

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `print` ni `except` desnudos.
- [ ] Los handlers son `async` y no bloquean con SQLite o `sleep`.
- [ ] El token y el `secret_token` no aparecen en logs ni en el repositorio.
- [ ] `parse_mode` escapa el texto del usuario.
- [ ] SQLite usa WAL, `busy_timeout`, claves foráneas y consultas parametrizadas.

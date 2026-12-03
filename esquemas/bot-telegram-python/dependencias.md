# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y dónde viven la configuración y los secretos. Un bot se instala en un servidor pequeño; cada dependencia es un coste de mantenimiento y de superficie. Esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero la biblioteca estándar (`sqlite3`, `logging`, `asyncio`, `dataclasses`, `json`) y la librería de Telegram, y solo entonces un paquete adicional.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | `python-telegram-bot` (PTB); `sqlite3`, `asyncio`, `logging` y `dataclasses` de la estándar |
| Desarrollo | `pytest`, `pytest-asyncio`, `pytest-cov`, `ruff`, `mypy`, `pip-audit`, `hatchling` |
| Webhook | El extra `python-telegram-bot[webhooks]` si se despliega con webhook |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que la biblioteca estándar o PTB no lo cubren.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia, el impacto en el arranque y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este documento.
4. Fijar la versión en `pyproject.toml`, actualizar `uv.lock` y commitear el lockfile.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Tamaño | ≤ 5 MB descomprimido y sin dependencias pesadas |
| Dependencias transitivas | ≤ 5 directas |
| Seguridad | `pip-audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos o `py.typed`; si no, se justifica |

## Dependencias aprobadas

| Paquete | Ámbito | Motivo |
|---|---|---|
| `python-telegram-bot` | Runtime | Cliente y `Application` de Telegram |
| `python-telegram-bot[webhooks]` | Runtime, opcional | Servidor de webhook cuando se despliega así |
| `httpx` | Runtime, si hay API externa | Cliente HTTP asíncrono |
| `pytest` + `pytest-cov` | Desarrollo | Pruebas y cobertura |
| `pytest-asyncio` | Desarrollo | Handlers y casos de uso asíncronos |
| `ruff` | Desarrollo | Formato y lint |
| `mypy` | Desarrollo | Tipos |
| `pip-audit` | Desarrollo | Auditoría de dependencias |
| `hatchling` | Desarrollo | Construcción del paquete |

`httpx` solo se instala si el bot llama a una API externa; si no, PTB ya cubre Telegram y no se añade nada.

## Sustituibles

No se instalan sin justificación: la plataforma o las dependencias aprobadas ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `aiogram` / `telebot` | PTB; cambiar de librería exige reescribir el esquema |
| `sqlalchemy` | `sqlite3` de la estándar para un bot pequeño |
| `pydantic` | `dataclass` + validación manual para configuración y modelos pequeños |
| `requests` | Cliente asíncrono (`httpx`) si hay API externa; `requests` bloquea el bucle |
| `python-dotenv` | Variables de entorno y `os.environ` |
| `loguru` | `logging` estándar |
| `apscheduler` | `JobQueue` de PTB si se necesita programación simple |
| `pickle` para estado | Estado en SQLite; `pickle` no se usa con datos no confiables |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- PTB se fija a una versión mayor (`>=21,<22`) y se actualiza con pruebas de handlers.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `uv tree` y `pip-audit` se revisan antes de cada entrega.
- El paquete declara `requires-python` y no se instala en versiones no soportadas.

## Configuración

- `BOT_TOKEN` obligatorio; si falta, el proceso no inicia.
- `BOT_ADMIN_IDS` lista separada por comas; se parsea a `frozenset[int]` al arrancar.
- `BOT_MODO` vale `polling` o `webhook`; en webhook, `BOT_WEBHOOK_URL` y `BOT_WEBHOOK_SECRETO` son obligatorios.
- `BOT_RUTA_BASE_DATOS` apunta al fichero SQLite; por defecto, `datos/bot.sqlite3`.
- `BOT_NIVEL_REGISTRO` controla el nivel de `logging`.
- `.env.example` se versiona con nombres y valores inocuos; `.env` está ignorado.
- La configuración se valida al arrancar y falla con un mensaje claro, sin volcar el token.

## Ejemplo

Incorrecto: añadir `requests` para una API externa y llamarla dentro del handler.

```python
import requests

respuesta = requests.get("https://api.ejemplo.com/datos", timeout=5)
```

Correcto: cliente asíncrono con timeout, o `urllib` en un hilo si es una llamada simple y justificada.

```python
async with httpx.AsyncClient(timeout=5) as cliente:
    respuesta = await cliente.get("https://api.ejemplo.com/datos")
```

Incorrecto: `sqlalchemy` para guardar dos tablas en un bot personal.

Correcto: `sqlite3` con consultas parametrizadas y migraciones SQL.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en las pruebas ni en el historial.
- [ ] La configuración valida al arrancar y no filtra el token en errores.

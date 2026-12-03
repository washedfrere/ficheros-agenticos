# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y dónde viven la configuración y los secretos. Una tarea programada se ejecuta sola y debe arrancar rápido; cada dependencia es un coste de mantenimiento y de superficie. Esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero la biblioteca estándar (`sqlite3`, `datetime`, `logging`, `pathlib`, `json`) y solo entonces un paquete adicional.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | Biblioteca estándar; `httpx` solo si hay API externa o alertas por HTTP |
| Desarrollo | `pytest`, `pytest-cov`, `ruff`, `mypy`, `pip-audit`, `hatchling` |
| Orquestación | GitHub Actions, cron o systemd; no se instala un scheduler |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que la biblioteca estándar no lo cubre.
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
| `httpx` | Runtime, opcional | Cliente HTTP para APIs y alertas |
| `pytest` + `pytest-cov` | Desarrollo | Pruebas y cobertura |
| `ruff` | Desarrollo | Formato y lint |
| `mypy` | Desarrollo | Tipos |
| `pip-audit` | Desarrollo | Auditoría de dependencias |
| `hatchling` | Desarrollo | Construcción del paquete |

`httpx` solo se instala si la tarea llama a una API o envía alertas por HTTP. Si no, no se añade nada al runtime.

## Sustituibles

No se instalan sin justificación: la plataforma o la biblioteca estándar ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `schedule` / `apscheduler` | El scheduler externo (cron, GitHub Actions, systemd) |
| `sqlalchemy` | `sqlite3` para estado y bloqueo |
| `requests` | `httpx` con timeout o `urllib` en un hilo |
| `python-dotenv` | Variables de entorno |
| `loguru` | `logging` estándar |
| `tenacity` | Bucle de reintentos acotado con `time.sleep` |
| `freezegun` / `time-machine` | Reloj inyectado en el código y en las pruebas |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- Las versiones de runtime se fijan con rangos compatibles; el lockfile decide la exacta.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `uv tree` y `pip-audit` se revisan antes de cada entrega.
- El paquete declara `requires-python` y no se instala en versiones no soportadas.

## Configuración

- `TAREA_RUTA_BASE_DATOS` apunta al fichero SQLite; por defecto, `datos/estado.sqlite3`.
- `TAREA_PERMITIR_BORRADO` habilita acciones destructivas; por defecto, `false`.
- `TAREA_LIMITE_LOTE` limita las operaciones por ejecución; por defecto, 100.
- `TAREA_URL_ALERTAS` es un secreto; si falta, la tarea no alerta pero no falla.
- `TAREA_NIVEL_REGISTRO` controla el nivel de `logging`.
- `.env.example` se versiona con nombres y valores inocuos; `.env` está ignorado.
- La configuración se valida al arrancar y falla con `2` sin volcar secretos.

## Ejemplo

Incorrecto: añadir `apscheduler` para programar dentro del proceso.

```python
from apscheduler.schedulers.blocking import BlockingScheduler

scheduler = BlockingScheduler()
scheduler.add_job(ejecutar, "cron", hour=3)
scheduler.start()
```

Correcto: el scheduler externo lanza el proceso una vez.

```bash
uv run python -m mi_tarea
```

Incorrecto: `requests` sin timeout y con reintentos infinitos.

Correcto: `httpx.Client` con timeout y reintentos acotados.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en las pruebas ni en el historial.
- [ ] La configuración valida al arrancar y no filtra secretos en errores.

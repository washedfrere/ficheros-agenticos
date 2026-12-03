# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y cómo se configura el servidor. Un servidor MCP expone acciones a un modelo; cada dependencia amplía la superficie y el riesgo. Esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero el SDK oficial y la biblioteca estándar, y solo entonces un paquete adicional.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | `mcp` (SDK oficial) y sus dependencias de esquema; `httpx` solo si hay API externa |
| Desarrollo | `pytest`, `pytest-asyncio`, `pytest-cov`, `ruff`, `mypy`, `pip-audit`, `hatchling` |
| Transporte HTTP | El servidor del SDK; TLS y autenticación en el proxy o en la configuración del despliegue |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que el SDK o la biblioteca estándar no lo cubren.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia, el impacto en la superficie y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este documento.
4. Fijar la versión en `pyproject.toml`, actualizar `uv.lock` y commitear el lockfile.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Tamaño | ≤ 20 MB descomprimido y sin dependencias pesadas |
| Dependencias transitivas | ≤ 10 directas |
| Seguridad | `pip-audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos o `py.typed`; si no, se justifica |

## Dependencias aprobadas

| Paquete | Ámbito | Motivo |
|---|---|---|
| `mcp` | Runtime | SDK oficial, FastMCP y transporte |
| `httpx` | Runtime, opcional | Cliente para APIs externas |
| `pytest` + `pytest-cov` | Desarrollo | Pruebas y cobertura |
| `pytest-asyncio` | Desarrollo | Tools y transporte asíncronos |
| `ruff` | Desarrollo | Formato y lint |
| `mypy` | Desarrollo | Tipos |
| `pip-audit` | Desarrollo | Auditoría de dependencias |
| `hatchling` | Desarrollo | Construcción del paquete |

`mcp` ya incluye Pydantic y el servidor HTTP; no se añaden por separado. `httpx` solo se instala si el servidor llama a una API externa.

## Sustituibles

No se instalan sin justificación: el SDK o la plataforma ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `fastapi` / `flask` | El servidor HTTP del SDK de MCP; no se duplica |
| `langchain` / `llama-index` | El servidor expone tools; el cliente decide el modelo |
| `requests` | `httpx` con timeout o `urllib` en un hilo |
| `click` / `typer` | El script de arranque del SDK |
| `python-dotenv` | Variables de entorno |
| `loguru` | `logging` estándar a `stderr` |
| `pydantic` explícito | Ya viene con `mcp`; se usa el que trae el SDK |
| `jsonschema` explícito | El SDK genera el esquema desde los tipos |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- El SDK se fija a una versión mayor (`>=1,<2`) y se actualiza con pruebas de contrato.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `uv tree` y `pip-audit` se revisan antes de cada entrega.
- El paquete declara `requires-python` y no se instala en versiones no soportadas.

## Configuración

- `MCP_TRANSPORTE` vale `stdio` o `streamable-http`; por defecto, `stdio`.
- `MCP_HOST` y `MCP_PUERTO` solo se usan en HTTP; por defecto, `127.0.0.1` y un puerto libre.
- `MCP_TOKEN` o la configuración de OAuth se leen del entorno o del gestor de secretos; nunca del repositorio.
- `MCP_DIRECTORIO_DATOS` limita las rutas que las tools pueden tocar.
- `MCP_NIVEL_REGISTRO` controla el nivel de `logging`; los logs van a `stderr`.
- `.env.example` documenta nombres y valores inocuos; `.env` está ignorado.
- La configuración se valida al arrancar; si falta un valor obligatorio, falla con `2` sin volcar secretos.

## Ejemplo

Incorrecto: añadir `fastapi` para exponer una tool por HTTP.

```python
from fastapi import FastAPI

app = FastAPI()
```

Correcto: usar el transporte del SDK.

```python
mcp.run(transport="streamable-http")
```

Incorrecto: `requests` dentro de una tool `async`.

Correcto: `httpx.AsyncClient` con timeout.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en las pruebas ni en el historial.
- [ ] La configuración valida al arrancar y no filtra secretos en errores.

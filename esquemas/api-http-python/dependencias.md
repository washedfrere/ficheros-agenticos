# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y dónde viven la configuración y los secretos. Una API tiene más superficie de dependencias que una CLI: framework, validación, base de datos y migraciones. Esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero la biblioteca estándar, después el framework y el driver elegidos y solo entonces un paquete adicional.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | `fastapi`, `uvicorn[standard]`, `pydantic`, `pydantic-settings`, `sqlalchemy`, `alembic`, `psycopg[binary]` |
| Desarrollo | `pytest`, `pytest-cov`, `httpx`, `ruff`, `mypy`, `pip-audit`, `testcontainers[postgres]` |
| Infraestructura | `hatchling` |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que la biblioteca estándar o las dependencias aprobadas no lo cubren.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia, el impacto en la imagen y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este documento.
4. Fijar la versión en `pyproject.toml`, actualizar `uv.lock` y commitear el lockfile.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Tamaño | ≤ 10 MB descomprimido y sin dependencias pesadas |
| Dependencias transitivas | ≤ 8 directas |
| Seguridad | `pip-audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos o `py.typed`; si no, se justifica |

## Dependencias aprobadas

| Paquete | Ámbito | Motivo |
|---|---|---|
| `fastapi` | Runtime | Framework HTTP y OpenAPI |
| `uvicorn[standard]` | Runtime | Servidor ASGI |
| `pydantic` | Runtime | Contratos y validación |
| `pydantic-settings` | Runtime | Configuración desde el entorno |
| `sqlalchemy` | Runtime | Persistencia y unidad de trabajo |
| `alembic` | Runtime | Migraciones del esquema |
| `psycopg[binary]` | Runtime | Driver PostgreSQL |
| `pyjwt[crypto]` | Runtime, si hay JWT | Validación de tokens y JWKS |
| `argon2-cffi` | Runtime, si hay contraseñas | Hash de contraseñas |
| `pytest` + `pytest-cov` | Desarrollo | Pruebas y cobertura |
| `httpx` | Desarrollo | Cliente de pruebas de la API |
| `testcontainers[postgres]` | Desarrollo | PostgreSQL efímero en integración |
| `ruff` | Desarrollo | Formato y lint |
| `mypy` | Desarrollo | Tipos |
| `pip-audit` | Desarrollo | Auditoría de dependencias |
| `hatchling` | Desarrollo | Construcción del paquete |

`asyncpg` no se incluye: el esquema usa SQLAlchemy síncrono con `psycopg`. Si el proyecto adopta async, se cambia el driver y se justifica. `pyjwt` y `argon2-cffi` solo se instalan si el servicio valida tokens o gestiona contraseñas; si delega la autenticación en un proveedor, se valida el JWT con JWKS y no se añade hashing propio.

## Sustituibles

No se instalan sin justificación: la plataforma o las dependencias aprobadas ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `flask` / `django` | `fastapi`; cambiar de framework exige reescribir el esquema |
| `sqlmodel` | `sqlalchemy` + `pydantic`; se separan contratos y tablas |
| `asyncpg` | `psycopg` en modo síncrono; solo se cambia con una decisión de arquitectura |
| `requests` | `httpx` en pruebas y `urllib` en runtime si hace falta |
| `python-dotenv` | `pydantic-settings` y variables del entorno |
| `loguru` | `logging` estándar |
| `passlib` | `argon2-cffi` o `bcrypt` directo, revisado |
| `orjson` | JSON estándar; se justifica solo por rendimiento medido |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- Las versiones de runtime se fijan con rangos compatibles; el lockfile decide la exacta.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `uv tree` y `pip-audit` se revisan antes de cada entrega.
- La versión de PostgreSQL se fija en la imagen y en `compose.yaml`; no se asume la del entorno.

## Configuración

- `pydantic-settings` valida el entorno al arrancar; si falta una variable obligatoria, la app no inicia.
- `.env.example` se versiona con nombres, comentarios y valores inocuos; `.env` está ignorado.
- `API_DATABASE_URL` no se registra; el mensaje de error no incluye la contraseña.
- Los secretos viven en Secrets Manager o en el gestor del despliegue, no en el repositorio.
- CORS, límites y nivel de registro son configuración, no constantes enterradas en el código.
- La configuración de pruebas usa una base de datos efímera y valores explícitos.

## Ejemplo

Incorrecto: añadir `flask` para una ruta auxiliar.

```python
from flask import Flask

app = Flask(__name__)
```

Correcto: un router de FastAPI en el árbol existente.

```python
from fastapi import APIRouter

router = APIRouter(prefix="/pedidos", tags=["pedidos"])
```

Incorrecto: usar `sqlmodel` para «escribir menos» y mezclar tabla y contrato.

Correcto: `PedidoTabla` en infraestructura, `Pedido` en dominio y `PedidoRespuesta` en la API.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en las pruebas ni en el historial.
- [ ] La configuración valida al arrancar y no filtra secretos en errores.

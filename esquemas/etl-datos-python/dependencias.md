# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y cómo se configura el pipeline. En datos, una dependencia pesada condiciona el arranque, la imagen y la reproducibilidad; esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero la biblioteca estándar (`csv`, `json`, `datetime`, `pathlib`, `logging`) y el motor elegido, y solo entonces un paquete adicional.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | `pandas`, `pyarrow`, `duckdb`; `httpx` solo si hay API externa |
| Desarrollo | `pytest`, `pytest-cov`, `ruff`, `mypy`, `pandas-stubs`, `pip-audit`, `hatchling` |
| Orquestación | cron, GitHub Actions, Airflow o Dagster; no se instala un scheduler en el pipeline |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que la biblioteca estándar o las dependencias aprobadas no lo cubren.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia, el impacto en memoria y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este documento.
4. Fijar la versión en `pyproject.toml`, actualizar `uv.lock` y commitear el lockfile.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Tamaño | ≤ 100 MB instalado si es una dependencia base; se justifica si supera |
| Dependencias transitivas | ≤ 10 directas |
| Seguridad | `pip-audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos o stubs mantenidos (`pandas-stubs`) |

## Dependencias aprobadas

| Paquete | Ámbito | Motivo |
|---|---|---|
| `pandas` | Runtime | Transformación tabular |
| `pyarrow` | Runtime | Parquet, tipos y conversión |
| `duckdb` | Runtime | Consultas SQL y validación |
| `httpx` | Runtime, opcional | Extracción de APIs |
| `pytest` + `pytest-cov` | Desarrollo | Pruebas y cobertura |
| `ruff` | Desarrollo | Formato y lint |
| `mypy` | Desarrollo | Tipos |
| `pandas-stubs` | Desarrollo | Tipos de pandas |
| `pip-audit` | Desarrollo | Auditoría de dependencias |
| `hatchling` | Desarrollo | Construcción del paquete |

`httpx` solo se instala si el pipeline extrae de una API. `pyarrow` es la dependencia de Parquet; no se sustituye por `fastparquet` sin una prueba de compatibilidad.

## Sustituibles

No se instalan sin justificación: la plataforma o las dependencias aprobadas ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `polars` | pandas; solo se cambia con una decisión de rendimiento medida |
| `pyspark` | pandas/DuckDB para el volumen del proyecto; Spark solo si no cabe |
| `sqlalchemy` | DuckDB o el driver del almacén; no se añade un ORM sin necesidad |
| `requests` | `httpx` con timeout o `urllib` en un hilo |
| `dbt` | SQL versionado en `sql/`; dbt se justifica si el proyecto lo adopta |
| `airflow` / `dagster` | El orquestador externo; no dentro del pipeline |
| `python-dotenv` | Variables de entorno |
| `loguru` | `logging` estándar |
| `pandera` | Contratos propios en `dominio/contratos.py`; se evalúa si crece |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- pandas se fija a la versión mayor 2; DuckDB y pyarrow se fijan con rangos compatibles.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `uv tree` y `pip-audit` se revisan antes de cada entrega.
- La versión de Python se declara en `requires-python`; el pipeline no se instala en versiones no soportadas.

## Configuración

- `config/pipeline.toml` declara fuentes, destinos, ventanas y límites; no contiene secretos.
- Las variables de entorno usan `ETL_`: `ETL_RUTA_DATOS`, `ETL_URL_API`, `ETL_RUTA_BRONCE`.
- Los secretos se leen del entorno o del gestor; si falta uno obligatorio, el proceso falla con `2`.
- `.env.example` documenta nombres y valores inocuos; `.env` está ignorado.
- La configuración se valida al arrancar; los límites (filas, nulos, tamaño) tienen valor por defecto explícito.
- La ventana de fechas se pasa por argumento o configuración; no se adivina.

## Ejemplo

Incorrecto: añadir `pyspark` para transformar 50 000 filas.

Correcto: pandas + DuckDB, que cubren el volumen y se prueban con fixtures pequeños.

Incorrecto: usar `fastparquet` sin comprobar la compatibilidad.

Correcto: `pyarrow` para escribir y leer Parquet, y una prueba de ida y vuelta.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en la configuración ni en el historial.
- [ ] El impacto en memoria y en el tiempo de ejecución está medido o justificado.

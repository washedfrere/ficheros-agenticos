# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y dónde viven la configuración y los secretos. En Lambda, cada dependencia pesa en el arranque en frío y en el tamaño del paquete; esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero la biblioteca estándar, después lo que ya incluye el runtime de Lambda (`boto3`, `botocore`) y solo entonces un paquete externo.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | Biblioteca estándar y `boto3`/`botocore` que provee Lambda |
| Desarrollo | `pytest`, `pytest-cov`, `moto`, `ruff`, `mypy`, `pip-audit` |
| Infraestructura | `aws-cdk-lib`, `constructs` |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que la biblioteca estándar o `boto3` no lo cubren.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia, el impacto en arranque en frío y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este documento.
4. Fijar la versión en `pyproject.toml`, actualizar `uv.lock` y commitear el lockfile.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Tamaño | ≤ 5 MB descomprimido si se carga en el arranque |
| Dependencias transitivas | ≤ 5 directas |
| Seguridad | `pip-audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos o `py.typed`; si no, se justifica |

## Dependencias aprobadas

| Paquete | Ámbito | Motivo |
|---|---|---|
| `boto3` | Runtime (proveído) | SDK de AWS; se fija la versión en pruebas locales |
| `pydantic` | Runtime, opcional | Validación de eventos en la frontera |
| `pytest` + `pytest-cov` | Desarrollo | Pruebas y cobertura |
| `moto` | Desarrollo | Simulación de servicios AWS en integración |
| `ruff` | Desarrollo | Formato y lint |
| `mypy` | Desarrollo | Tipos |
| `pip-audit` | Desarrollo | Auditoría de dependencias |
| `aws-cdk-lib` + `constructs` + CDK CLI (Node) | Infraestructura | Definición y síntesis de la infraestructura |

`pydantic` solo se instala si se valida en la frontera; si no, se usan `dataclass` y validación manual. `aws-lambda-powertools` no se incluye por defecto: si se necesita, entra por el procedimiento y se mide el impacto.

## Sustituibles

No se instalan sin justificación: la plataforma o la biblioteca estándar ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `requests` | `urllib.request` o `httpx` solo si se necesita HTTP avanzado |
| `python-dotenv` | Variables de entorno de Lambda y `.env` solo en local |
| `loguru` | `logging` estándar con formato JSON |
| `pandas` | `csv`, `json` y comprensiones si el volumen es pequeño |
| `click` / `typer` | No aplica: la entrada es un evento, no una CLI |
| `boto3` en runtime | Ya lo provee Lambda; no se empaqueta de nuevo salvo requisito de versión |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- Las versiones de runtime se fijan con rangos compatibles; el lockfile decide la exacta.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `uv tree` y `pip-audit` se revisan antes de cada entrega.
- La versión de `boto3` de pruebas se alinea con la del runtime de Lambda; si no coincide, se documenta.

## Configuración

- `.env.example` se versiona con nombres, comentarios y valores inocuos; nunca con valores reales.
- `.env` y sus variantes locales están en `.gitignore`; no se despliega.
- La configuración se valida al cargar el módulo; si falta una variable obligatoria, la función falla con un error claro.
- Los secretos no se pasan como variables de entorno en claro: se leen de Secrets Manager o SSM.
- Los nombres de variables siguen `UPPER_SNAKE_CASE` y no se reutilizan entre funciones sin motivo.

## Ejemplo

Incorrecto: añadir `pandas` para sumar tres columnas.

```python
import pandas as pd

def total(lineas):
    return pd.DataFrame(lineas)["importe"].sum()
```

Correcto: biblioteca estándar.

```python
def total(lineas: list[Linea]) -> int:
    return sum(linea.importe for linea in lineas)
```

Incorrecto: `requests` solo para una llamada.

Correcto: `urllib.request` si es una llamada simple; si hace falta reintentos y timeouts finos, se justifica `httpx` y se mide el arranque.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en las pruebas ni en el historial.
- [ ] El impacto en el arranque en frío está medido o justificado.

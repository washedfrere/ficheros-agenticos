# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y cómo se construye la infraestructura. En CDK, la versión del CLI, la librería y las construcciones L3 condicionan el synth; esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. `aws-cdk-lib` y `constructs` cubren la infraestructura; no se añade un framework alternativo.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | `aws-cdk-lib`, `constructs` |
| Desarrollo | `pytest`, `pytest-cov`, `ruff`, `mypy`, `pip-audit`, `hatchling` |
| CLI | El CLI de CDK (Node) con `npx cdk`; no se instala un CLI Python |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que `aws-cdk-lib` o un constructo L2/L3 no lo cubren.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia, el impacto en synth y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este documento.
4. Fijar la versión en `pyproject.toml` y en `cdk.json` si aplica; actualizar `uv.lock`.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Tamaño | ≤ 50 MB instalado si es una dependencia de infraestructura |
| Dependencias transitivas | ≤ 10 directas |
| Seguridad | `pip-audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos (jsii) o stubs mantenidos |

## Dependencias aprobadas

| Paquete | Ámbito | Motivo |
|---|---|---|
| `aws-cdk-lib` | Runtime | Constructos L2/L3 y recursos AWS |
| `constructs` | Runtime | Base de constructos |
| `pytest` + `pytest-cov` | Desarrollo | Pruebas y cobertura |
| `ruff` | Desarrollo | Formato y lint |
| `mypy` | Desarrollo | Tipos |
| `pip-audit` | Desarrollo | Auditoría de dependencias |
| `hatchling` | Desarrollo | Construcción del paquete |

`aws-cdk-lib` incluye los módulos de servicio (`aws_s3`, `aws_iam`, etc.); no se instalan por separado salvo que el proyecto lo justifique.

## Sustituibles

No se instalan sin justificación: CDK o AWS ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `terraform` / `pulumi` | CDK; cambiar de herramienta exige reescribir el esquema |
| `serverless` / `sam` | CDK; el esquema de Lambda ya cubre SAM/CDK |
| `boto3` | El SDK de AWS solo si un custom resource lo necesita; se justifica |
| `cdk-nag` | Se evalúa como extra de cumplimiento; no es obligatorio |
| `pyyaml` | TOML para configuración; YAML solo si la herramienta lo exige |
| `python-dotenv` | Variables de entorno |
| `loguru` | `logging` estándar |
| `constructs` duplicado | Ya viene con `aws-cdk-lib`; no se declara dos veces |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- `aws-cdk-lib` y el CLI de CDK se mantienen en versiones compatibles; se actualizan juntos.
- El CLI es Node: se fija la versión en `package.json` o en `.nvmrc` si el proyecto lo usa.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con `cdk diff` y pruebas.
- `uv tree` y `pip-audit` se revisan antes de desplegar.
- Un cambio de versión mayor de CDK se prueba en `dev` antes de `prod`.

## Configuración

- `entornos/<entorno>.toml` declara cuenta, región, tamaños y flags; no contiene secretos.
- `CDK_ENTORNO` selecciona el entorno; por defecto, `dev`.
- `CDK_CUENTA` y `CDK_REGION` pueden sobrescribir el TOML en CI, con validación.
- Los secretos se referencian por ARN o nombre y se leen en runtime, no en synth.
- `.env.example` documenta nombres y valores inocuos; `.env` está ignorado.
- `cdk.context.json` se versiona solo si es estable y no sensible.

## Ejemplo

Incorrecto: añadir `boto3` para crear un bucket en la app.

```python
import boto3

boto3.client("s3").create_bucket(Bucket="mi-bucket")
```

Correcto: un constructo L2 de CDK.

```python
from aws_cdk import aws_s3 as s3

s3.Bucket(self, "BucketDatos", versioned=True)
```

Incorrecto: fijar el CLI a una versión distinta de `aws-cdk-lib`.

Correcto: actualizar ambos y pasar `npx cdk synth` y las pruebas.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] `aws-cdk-lib` y el CLI son compatibles.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en TOML ni en el contexto.

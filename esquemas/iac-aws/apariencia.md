# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, CDK, entornos, despliegue y CLI. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.13.
- Herramienta: AWS CDK v2 en Python; CLI de CDK (Node).
- Entornos: dev y prod, con cuentas o regiones separadas.
- Empaquetado: `uv` + `hatchling`.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest + `aws-cdk-lib.assertions` + snapshots.
- Interfaz: ninguna; la copia visual es de referencia y no se aplica.

Si el proyecto cambia de herramienta o de entornos, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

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
2. Dependencias externas (`aws_cdk`).
3. Módulos del proyecto (`constructos`, `stacks`, `comun`).
4. Relativos del propio paquete.

```python
from dataclasses import dataclass
from pathlib import Path

from aws_cdk import App, Environment, Tags
from aws_cdk import aws_s3 as s3

from constructos.almacen import AlmacenDatos
from stacks.datos import DatosStack

from .configuracion import cargar_entorno
```

- Imports absolutos desde `src/`; relativos solo dentro del mismo paquete y a un nivel.
- Sin comodines (`from x import *`).
- Sin imports dentro de funciones salvo carga diferida justificada, con comentario.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores y validación

- La configuración se valida al cargar: cuenta, región, entorno y tamaños obligatorios.
- `ErrorDeConfiguracion` para un TOML inválido o un valor fuera de rango; el synth falla con un mensaje claro.
- Prohibido `raise Exception`, `raise "error"` o errores sin mensaje.
- Prohibido `print`; se usa `Annotations` de CDK para avisos de síntesis y `logging` para scripts.
- Un valor inseguro (bucket público, IAM `*`, retención `DESTROY` en prod) se rechaza o se marca con `Annotations.of(...).add_error`.
- La app no silencia una excepción de configuración: falla antes de sintetizar.

```python
class ErrorDeConfiguracion(Exception):
    """La configuración del entorno no es válida."""


def validar_entorno(entorno: str) -> None:
    if entorno not in {"dev", "prod"}:
        raise ErrorDeConfiguracion(f"Entorno no soportado: {entorno}")
```

## Registro y synth

- La app no escribe logs de negocio; `cdk synth` imprime la plantilla y los avisos.
- Los scripts de `scripts/` usan `logging`; nunca `print`.
- Se registran los datos no sensibles del entorno: nombre, cuenta enmascarada y región.
- Nunca se registran secretos, ARNs con cuenta completa ni contenido de `cdk.context.json`.

## CDK

- `app.py` crea `App()`, carga el entorno, crea los stacks y aplica tags.
- Cuenta y región se leen de `entornos/<entorno>.toml` o de variables; nunca se hardcodean.
- Un stack por dominio y entorno; los constructos agrupan recursos con el mismo ciclo de vida.
- Las props son `dataclass` o clases tipadas; un constructo no lee variables de entorno por su cuenta.
- `RemovalPolicy` es explícita; en prod, `RETAIN` para datos y `DESTROY` solo para recursos efímeros.
- Los tags se aplican una vez en la app: `Proyecto`, `Entorno`, `Propietario`, `Coste`.
- Los `CfnOutput` documentan solo lo necesario (ARN, nombre, endpoint); no exponen secretos.
- Sin `CfnResource` crudo si hay un L2/L3; si se usa, se comenta el motivo.
- Los IDs de constructo son estables; un cambio se revisa con `cdk diff`.

## Entornos y despliegue

- `dev` y `prod` viven en cuentas o regiones separadas; nunca comparten estado.
- `cdk bootstrap` se ejecuta por cuenta/región y se documenta; no se versiona el estado.
- `npx cdk synth` debe pasar sin avisos de credenciales ni de recursos sin política.
- `npx cdk diff` se revisa antes de cada despliegue; un cambio destructivo se aprueba explícitamente.
- El despliegue se hace desde CI con un rol de mínimo privilegio, no desde una cuenta personal.
- `cdk.context.json` se versiona solo si es estable y no contiene datos sensibles; si no, se ignora.

## CLI

- El CLI de CDK es una herramienta Node; `aws-cdk-lib` es la librería Python. Se invoca con `npx cdk` o con el CLI instalado, no con `uv run`.
- La versión del CLI y de `aws-cdk-lib` se mantienen compatibles.
- `cdk.json` apunta a `uv run python -m <paquete>.app` o a la ruta de `app.py`.
- Los comandos del proyecto viven en `scripts/` o en el README; no se inventan alias.

## Ejemplo

Incorrecto:

```python
stack = DatosStack(app, "Datos", env=Environment(account="123456789012", region="eu-west-1"))
bucket = s3.Bucket(stack, "Bucket", public_read_access=True)
```

Correcto:

```python
entorno = cargar_entorno("dev")
stack = DatosStack(
    app,
    f"Datos{entorno.sufijo}Stack",
    env=Environment(account=entorno.cuenta, region=entorno.region),
)
```

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `print` ni `except` desnudos.
- [ ] La configuración se valida y falla antes de sintetizar.
- [ ] Cuenta, región y secretos no están hardcodeados.
- [ ] Las políticas y retenciones son explícitas.
- [ ] `npx cdk synth` y `npx cdk diff` pasan y se revisan.

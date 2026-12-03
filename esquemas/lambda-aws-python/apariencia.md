# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, registro, modismos, Lambda y CDK. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.13.
- Nube: AWS Lambda.
- Infraestructura: AWS CDK v2 en Python.
- Dependencias: `uv`, `pyproject.toml` y `uv.lock`.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest + moto.
- Interfaz: ninguna; la copia visual es de referencia y no se aplica.

Si el proyecto usa otro runtime, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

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

El formateador se ejecuta antes de cada commit. Un cambio que solo reformatea se separa del cambio funcional. `mypy` se ejecuta sobre `src/` en modo estricto; `infra/` puede usar un modo menos estricto si CDK lo exige, pero nunca `ignore_errors`.

## Imports

Cuatro grupos, separados por una línea en blanco y ordenados por Ruff (isort):

1. Biblioteca estándar.
2. Dependencias externas.
3. Módulos del proyecto (`dominio`, `comun`, `funciones`).
4. Relativos del propio paquete.

```python
from dataclasses import dataclass
from datetime import UTC, datetime

import boto3
from pydantic import BaseModel

from dominio.pedidos.modelos import Pedido
from funciones.procesar_pedido.casos_uso import procesar_pedido

from .adaptadores.pedidos_dynamodb import RepositorioPedidosDynamoDB
```

- Imports absolutos desde `src/`; relativos solo dentro del mismo paquete y a un nivel.
- Sin comodines (`from x import *`).
- Sin imports dentro de funciones salvo carga diferida justificada por arranque en frío, con comentario.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores

- Se lanza `ErrorDeDominio` con un código estable y un mensaje en español.
- Prohibido `raise Exception`, `raise "error"` o errores sin mensaje.
- `except` específico y `raise ... from error` para conservar la causa.
- Prohibido el `except` desnudo y el `except Exception: pass`.
- El handler traduce `ErrorDeDominio` a una respuesta estructurada (`{"codigo": ..., "mensaje": ...}`) sin traza ni detalles internos.
- Los errores inesperados se registran con su traza en CloudWatch y se devuelve un mensaje genérico.
- No se capturan errores en cada capa: se capturan en el límite.

```python
class ErrorDeDominio(Exception):
    """Error de negocio con código estable."""

    def __init__(self, codigo: str, mensaje: str) -> None:
        super().__init__(mensaje)
        self.codigo = codigo
```

## Registro

- Prohibido `print`; se usa el módulo `comun/registro.py`.
- Formato JSON en una línea, con `nivel`, `mensaje`, `evento`, `request_id` y campos de contexto.
- Niveles: `DEBUG` en desarrollo, `INFO` para flujo, `WARNING` para lo recuperable, `ERROR` para lo que requiere atención.
- Se registran eventos, no frases: `registro.info("pedido.procesado", pedido_id=pedido.id)`.
- Nunca se registran secretos, tokens, correos, teléfonos, nombres completos ni el evento completo de Lambda.
- El nivel se controla con una variable de entorno; por defecto `INFO`.

## Python

- Tipos en todas las firmas públicas; prohibido `Any` salvo en una frontera ya validada y documentada.
- `dataclass(frozen=True)` para modelos de dominio; `Protocol` para puertos; `Enum` solo si aporta estados cerrados.
- `pathlib` en lugar de `os.path`; context managers para ficheros y clientes.
- Sin valores por defecto mutables; sin estado global mutable.
- Sin `eval` ni `exec`; para aleatoriedad de seguridad, `secrets`.
- `async` solo si la función lo necesita de verdad; Lambda síncrona por defecto.
- Preferir comprensiones y funciones puras; los efectos, en adaptadores.
- No se usa `# type: ignore` sin un código de error y un motivo en la misma línea.

## Lambda

- `handler.py` solo valida la entrada, llama al caso de uso y construye la respuesta.
- Los clientes de AWS se crean al cargar el módulo, no en cada invocación.
- Sin llamadas de red al importar; la configuración se valida y falla rápido.
- Las dependencias pesadas se importan de forma diferida si no se usan en todos los caminos.
- El evento se tipa con un modelo validado; no se navega un `dict` sin comprobar.
- La respuesta es un `dict` serializable; los errores de negocio no lanzan una excepción no controlada.
- La idempotencia se diseña en el caso de uso, no en el handler.

## CDK

- Python con tipos; un stack por entorno o dominio, constructos reutilizables en `infra/constructos/`.
- El CLI de CDK es una herramienta **Node**; `aws-cdk-lib` es la librería Python. Se invoca con `npx cdk` o con el CLI instalado, no con `uv run`.
- Cuenta, región y nombres se leen del contexto o de variables; nunca se hardcodean.
- Los permisos IAM se declaran con el recurso mínimo, no con `*`.
- `RemovalPolicy` y `auto_delete_objects` se declaran de forma explícita.
- Los secretos no se pasan por parámetros de synth ni por variables de entorno en claro.
- `npx cdk synth` debe pasar sin avisos de credenciales ni de recursos sin política.

## Interfaz

No aplica. El esquema no genera UI; no se usan tokens, CSS ni componentes. La copia de `sistema-visual-normalizado/` es solo una referencia de marca para documentación o una futura interfaz.

## Ejemplo

Incorrecto:

```python
import boto3

def handler(event, context):
    tabla = boto3.resource("dynamodb").Table("pedidos")
    total = 0
    for linea in event["lineas"]:
        total += linea["precio"] * linea["cantidad"]
    tabla.put_item(Item={"id": event["id"], "total": total})
    return total
```

Correcto:

```python
from funciones.procesar_pedido.casos_uso import procesar_pedido
from funciones.procesar_pedido.modelos import EventoPedido


def handler(evento: dict[str, object], contexto: object) -> dict[str, object]:
    """Procesa un pedido recibido por Lambda."""
    entrada = EventoPedido.validar(evento)
    resultado = procesar_pedido(entrada)
    return {"pedido_id": resultado.pedido_id, "total": resultado.total}
```

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `print` ni `except` desnudos.
- [ ] El registro es JSON, sin datos personales y con `request_id`.
- [ ] El handler es fino y los clientes se crean fuera de él.
- [ ] `npx cdk synth` pasa y no hay cuentas, regiones ni secretos hardcodeados.

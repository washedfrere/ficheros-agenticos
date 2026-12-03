# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, registro, asincronía, FastMCP, esquemas y transporte. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.13.
- SDK: MCP Python SDK (`mcp`) con `FastMCP`.
- Transporte: `stdio` en local; `streamable-http` en remoto.
- Empaquetado: `uv` + `hatchling`; script `mi-mcp`.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest + pytest-asyncio.
- Interfaz: ninguna; la copia visual es de referencia y no se aplica.

Si el proyecto cambia de transporte o de SDK, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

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
2. Dependencias externas (incluido `mcp`).
3. Módulos del proyecto (`servidor`, `herramientas`, `aplicacion`, `dominio`).
4. Relativos del propio paquete.

```python
import asyncio
from dataclasses import dataclass

from mcp.server.fastmcp import FastMCP

from aplicacion.casos_uso.crear_pedido import crear_pedido
from dominio.modelos import PedidoEntrada

from .errores import responder_error
```

- Imports absolutos desde `src/`; relativos solo dentro del mismo paquete y a un nivel.
- Sin comodines (`from x import *`).
- Sin imports dentro de funciones salvo carga diferida justificada, con comentario.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores

- El dominio lanza `ErrorDeDominio` con un código estable; no conoce MCP.
- La tool traduce el error a un error de herramienta del SDK o a un resultado con `{ ok: false, codigo }`; se elige una convención y se mantiene.
- Prohibido `raise Exception`, `raise "error"` o errores sin mensaje.
- `except` específico y `raise ... from error` para conservar la causa.
- Prohibido el `except` desnudo y el `except Exception: pass`.
- Un error inesperado se registra y devuelve un mensaje genérico; no se filtra la traza al cliente.
- Los errores de validación del esquema se devuelven antes de ejecutar el caso de uso.

```python
class ErrorDeDominio(Exception):
    """Error de negocio con código estable."""

    def __init__(self, codigo: str, mensaje: str) -> None:
        super().__init__(mensaje)
        self.codigo = codigo
```

## Registro

- **`stdout` es el protocolo en stdio:** prohibido `print`, `logging.StreamHandler()` por defecto y cualquier salida por `stdout`. Los logs van a `stderr`.
- En HTTP, el registro va a `stderr` o a un fichero; nunca al cuerpo de la respuesta.
- Se registra la tool, el resultado y la duración; nunca el payload completo ni datos personales.
- Niveles: `DEBUG` en desarrollo, `INFO` para flujo, `WARNING` para lo recuperable, `ERROR` para lo que requiere atención.
- Se registran eventos, no frases: `registro.info("tool.fin", tool="crear_pedido", ok=True)`.
- El `request_id` de la sesión se incluye cuando el SDK lo expone.

## Asincronía

- Las tools son `async`; no se bloquea el bucle de eventos.
- Las operaciones síncronas pesadas (SQLite, ficheros grandes) se ejecutan con `asyncio.to_thread`.
- Las llamadas HTTP usan un cliente asíncrono con timeout.
- Prohibido `time.sleep`; se usa `asyncio.sleep`.
- Las tareas de fondo se cancelan al cerrar el servidor.
- Un timeout de tool devuelve un error claro; no deja la operación a medias sin registrar.

## FastMCP

- `servidor.py` crea `FastMCP("mi-servidor")` y registra los módulos de superficie.
- `@mcp.tool()` con tipos y docstring; el SDK genera el esquema.
- `@mcp.resource("mi-mcp://...")` con MIME type y contenido serializable; las plantillas validan sus parámetros.
- `@mcp.prompt()` parametrizado y sin efectos; no lee secretos ni llama a tools.
- Las anotaciones de la tool (lectura, destructiva, idempotente) reflejan el efecto real.
- El nombre de la tool es único y estable; un cambio de esquema se versiona.
- Los modelos de entrada y salida son `dataclass` o modelos Pydantic; no se devuelven diccionarios sin esquema.
- `Context` se usa para progreso y logs, no para lógica de negocio.

## Transporte

- `stdio`: el cliente lanza el proceso; la configuración llega por entorno y argumentos. Nada se escribe en `stdout` salvo el protocolo.
- `streamable-http`: TLS obligatorio, autenticación, límite de tamaño y timeout; no se expone sin proxy.
- El host y el puerto se leen de configuración; por defecto, `127.0.0.1`, no `0.0.0.0`.
- El servidor no registra el token de autenticación ni las cabeceras completas.
- El apagado cierra clientes y conexiones de forma ordenada.

## Interfaz

No aplica. El esquema no genera UI; no se usan tokens, CSS ni componentes. La copia de `sistema-visual-normalizado/` es solo una referencia de marca para documentación o un futuro panel.

## Ejemplo

Incorrecto:

```python
@mcp.tool()
def crear_pedido(datos: dict) -> dict:
    print("creando", datos)
    return {"ok": True}
```

Correcto:

```python
@mcp.tool()
async def crear_pedido(entrada: PedidoEntrada) -> PedidoSalida:
    """Crea un pedido y devuelve su identificador."""
    pedido = await crear_pedido_caso_uso(entrada)
    registro.info("tool.fin", tool="crear_pedido", pedido_id=pedido.id)
    return PedidoSalida.desde_dominio(pedido)
```

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `print` ni `except` desnudos.
- [ ] `stdout` solo lleva el protocolo; los logs van a `stderr`.
- [ ] Las tools son `async` y no bloquean.
- [ ] Las tools tienen tipos, docstring y anotaciones de efecto.
- [ ] El transporte remoto usa TLS, autenticación y límites.

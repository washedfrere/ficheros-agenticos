# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En un servidor MCP se verifica el dominio, los casos de uso, las tools y el contrato de la superficie contra un cliente real; no se depende de un modelo.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Dominio, casos de uso y tools con dobles |
| Contrato | Una minoría | `pruebas/contrato/` | `list_tools`, esquemas, resources y prompts |
| Integración | Una minoría | `pruebas/integracion/` | Transporte stdio, handshake y errores |

La suite obligatoria es unidad + contrato. La integración con stdio se ejecuta antes de publicar.

## Qué se prueba

- Las reglas de dominio y sus bordes: cero, negativo, vacío, límite, `None`, duplicado.
- Los casos de uso: puertos invocados, errores y resultados.
- Las tools: validación de entrada, resultado y error.
- El esquema de la tool: nombres, parámetros, tipos, obligatoriedad y descripción.
- Las anotaciones de efecto: lectura, escritura, destructiva e idempotente.
- Los recursos: URI, MIME type, contenido y parámetros inválidos.
- Los prompts: parámetros, plantilla y ausencia de efectos.
- El transporte: handshake, `list_tools`, `call_tool`, `read_resource` y `get_prompt`.
- Que `stdout` no contenga logs ni ruido en stdio.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- El comportamiento de un modelo o de un cliente concreto.
- La red real ni la API de un tercero.
- Los internals del SDK de MCP.
- El texto exacto de una descripción larga; se comprueba que existe y nombra el efecto.
- Detalles privados: se prueba la API pública, no la función auxiliar.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/<paquete>/dominio/` | 90 % | 85 % |
| `src/<paquete>/aplicacion/` | 85 % | 80 % |
| `src/<paquete>/herramientas/` | 85 % | 80 % |
| `src/` completo | 85 % | 80 % |

Se excluyen `__init__.py`, configuración, `__main__.py`, `servidor.py` y código generado. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin red real, sin reloj real y sin aleatoriedad sin semilla.
- Aislada: cada prueba crea su estado; ninguna depende del orden.
- Limpieza después de cada prueba: variables de entorno, mocks y temporales.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/`.
- El contrato de la superficie vive en `pruebas/contrato/prueba_contrato.py`.
- Funciones `async def prueba_<comportamiento>(...)` en tools y transporte.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.

## Ejemplo

```python
import pytest

from herramientas.pedidos import crear_pedido
from dominio.modelos import PedidoEntrada


@pytest.mark.asyncio
async def prueba_crea_pedido_devuelve_id() -> None:
    entrada = PedidoEntrada(cliente_id="cliente-1", lineas=[])

    salida = await crear_pedido(entrada)

    assert salida.pedido_id
```

## Contrato de la superficie

```python
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def prueba_lista_las_tools() -> None:
    parametros = StdioServerParameters(command="uv", args=["run", "mi-mcp"])
    async with stdio_client(parametros) as (lectura, escritura):
        async with ClientSession(lectura, escritura) as sesion:
            await sesion.initialize()
            herramientas = await sesion.list_tools()

    nombres = {herramienta.name for herramienta in herramientas.tools}
    assert "crear_pedido" in nombres
```

- Se comprueba que cada tool esperada aparece y que su esquema tiene los campos y tipos documentados.
- Se comprueba que una tool de escritura está marcada como tal y una de lectura no.
- Se comprueba que una llamada inválida devuelve un error y no una traza.
- Se comprueba que un recurso devuelve el MIME type y el contenido esperados.
- Se comprueba que un prompt se renderiza con sus parámetros.
- El esquema se versiona; un cambio incompatible sube la versión del servidor.

## Integración y transporte

- El servidor se lanza con `uv run mi-mcp` y el transporte `stdio`; se usa un entorno aislado.
- Se comprueba el handshake y que `stdout` solo lleva el protocolo.
- Se comprueba que un error de tool no rompe la sesión.
- El transporte HTTP se prueba con un cliente local y TLS de prueba; no se expone a Internet.
- Los timeouts y límites se prueban con una tool lenta y un payload grande.

## Comandos

```bash
uv run pytest
uv run pytest -m "not integracion"
uv run pytest --cov
uv build
```

La CI ejecuta pruebas, cobertura y `uv build`; un fallo bloquea la fusión.

## Protocolo ante un bug

1. Escribir una prueba que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa y el contrato.
4. Dejar la prueba en el repositorio: es la documentación del fallo.

## Verificación

- [ ] El dominio y los casos de uso tienen prueba.
- [ ] Cada tool tiene prueba de éxito, error y validación.
- [ ] El contrato `list_tools` cubre nombres, esquemas y descripciones.
- [ ] Resources y prompts tienen prueba de contrato.
- [ ] El transporte stdio no mezcla logs en `stdout`.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

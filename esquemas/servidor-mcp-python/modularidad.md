# Modularidad

Qué decide: cuándo un módulo es demasiado grande, cuándo una función hace demasiado y cuándo se divide. Es donde más se desvía un agente, así que los límites son números, no adjetivos.

## Límites

| Unidad | Mínimo | Máximo | Cómo se mide |
|---|---:|---:|---|
| Módulo | 40 | 250 líneas | Líneas totales, docstrings incluidos |
| Función o método | — | 40 líneas | Del `def` a la última línea del cuerpo |
| Parámetros | — | 4 | Posicionales y opcionales; un objeto cuenta como uno |
| Anidamiento | — | 3 niveles | `if`/`for`/`while`/`try`/`async with` dentro de una función |
| Complejidad ciclomática | — | 10 | Ramas + 1 (Ruff `C901`) |
| Símbolos públicos | 1 | 5 | Tools, resources o prompts por módulo |
| Tool individual | — | 40 líneas | Un efecto o una consulta |
| `servidor.py` | — | 250 líneas | Registro de la superficie |
| `__main__.py` | — | 120 líneas | Configuración y transporte |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, `__main__.py`, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_mcp`, `utilidades_servidor` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- Un módulo de herramientas mezcla dos dominios.
- Una tool mezcla lectura y escritura.
- Un recurso devuelve datos de dos fuentes sin relación.
- Para entender una parte hay que leer el módulo entero.

## No dividir cuando

- El módulo tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un módulo nuevo con una función de una línea y un único uso.
- Se crea una dependencia circular.
- Se duplican tipos, esquemas o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener.

## Funciones

- Una función, un nivel de abstracción: o valida, o calcula, o persiste, o responde; no las cuatro cosas.
- Máximo 4 parámetros. A partir de ahí, un `dataclass` con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento (`crear(datos, notificar)`): dos tools o un parámetro con nombre.
- Sin valores por defecto mutables (`def f(x=[])`): usa `None` y crea dentro.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; los efectos (red, disco, base de datos) viven en infraestructura.
- El nombre empieza por verbo: `crear_pedido`, `listar_pedidos`, `leer_informe`.
- Una tool no ejecuta SQL ni HTTP; un caso de uso no conoce `FastMCP`.

## Excepciones

Solo para `__init__.py`, configuración, `__main__.py`, código generado y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: esquema generado, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: un módulo `pedidos.py` de 300 líneas que registra seis tools, valida, consulta SQLite, llama a una API, formatea tres respuestas y escribe logs por `stdout`.

Correcto:

```text
src/mi_mcp/
├─ servidor.py                     # registro                    (~80 líneas)
├─ herramientas/pedidos.py         # tools de pedidos            (~100 líneas)
├─ aplicacion/casos_uso/crear_pedido.py  # orquesta              (~80 líneas)
├─ dominio/reglas.py               # reglas                      (~70 líneas)
└─ infraestructura/pedidos_sqlite.py      # persistencia        (~90 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de cálculo con escritura.

```python
def procesar(datos, sesion, activo, limite, fecha):
    if activo:
        for fila in datos:
            if fila:
                if limite > 0:
                    sesion.add(fila)
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

```python
from collections.abc import Sequence


def filtrar_filas(filas: Sequence[str], limite: int) -> list[str]:
    return [fila.strip() for fila in filas if fila.strip()][:limite]
```

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada tool, resource o prompt pertenece a una sola responsabilidad.
- [ ] `servidor.py` registra y no implementa.
- [ ] Las tools no ejecutan SQL ni HTTP.
- [ ] No hay dependencias circulares ni valores por defecto mutables.

# Modularidad

Qué decide: cuándo un módulo es demasiado grande, cuándo una función hace demasiado y cuándo se divide. Es donde más se desvía un agente, así que los límites son números, no adjetivos.

## Límites

| Unidad | Mínimo | Máximo | Cómo se mide |
|---|---:|---:|---|
| Módulo | 40 | 250 líneas | Líneas totales, docstrings incluidos |
| Función o método | — | 40 líneas | Del `def` a la última línea del cuerpo |
| Parámetros | — | 4 | Posicionales, por clave y opcionales; un objeto cuenta como uno |
| Anidamiento | — | 3 niveles | `if`/`for`/`while`/`try`/`with` dentro de una función |
| Complejidad ciclomática | — | 10 | Ramas + 1 (Ruff `C901`) |
| Símbolos públicos | 1 | 5 | Funciones y clases exportadas por módulo |
| `main.py` | — | 120 líneas | Fábrica, routers y manejadores |
| `api/rutas/<recurso>.py` | — | 250 líneas | Un recurso por router |
| `api/esquemas.py` | — | 250 líneas | Contratos de entrada y salida |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, `main.py`, migraciones, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_pedidos`, `utilidades_api` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- Un router mezcla varios recursos o verbos con lógica distinta.
- Un caso de uso tiene más de una operación de negocio.
- Un contrato Pydantic mezcla entrada, salida y persistencia.
- Para entender una parte hay que leer el módulo entero.

## No dividir cuando

- El módulo tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un módulo nuevo con una función de una línea y un único uso.
- Se crea una dependencia circular.
- Se duplican modelos, constantes o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener.

## Funciones

- Una función, un nivel de abstracción: o valida, o calcula, o persiste, o responde; no las cuatro cosas.
- Máximo 4 parámetros. A partir de ahí, un `dataclass` con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento (`crear(datos, notificar)`): dos funciones o un parámetro con nombre.
- Sin valores por defecto mutables (`def f(x=[])`): usa `None` y crea dentro.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; los efectos (base de datos, red, reloj) viven en infraestructura y en el caso de uso.
- El nombre empieza por verbo: `crear_pedido`, `listar_pedidos`, `validar_entrada`.
- La ruta no contiene reglas; el caso de uso no contiene HTTP; el repositorio no contiene reglas.

## Excepciones

Solo para `__init__.py`, configuración, `main.py`, migraciones, código generado y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: migracion generada, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: un router `pedidos.py` de 300 líneas que valida, consulta la base de datos, calcula descuentos, escribe la respuesta y registra el error.

Correcto:

```text
src/mi_api/
├─ api/rutas/pedidos.py             # HTTP                      (~100 líneas)
├─ aplicacion/casos_uso/crear_pedido.py  # orquestación         (~80 líneas)
├─ dominio/pedidos/reglas.py        # cálculo                   (~70 líneas)
└─ infraestructura/repositorios/pedidos_sqlalchemy.py  # SQL   (~90 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de validación con persistencia.

```python
def crear(sesion, datos, usuario, activo, fecha):
    if activo:
        if datos:
            if usuario:
                if fecha:
                    sesion.add(datos)
```

Función correcta: una responsabilidad y un parámetro con nombre.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class SolicitudPedido:
    cliente_id: str
    lineas: tuple[Linea, ...]


def validar_pedido(solicitud: SolicitudPedido) -> None:
    if not solicitud.lineas:
        raise ErrorDeDominio("pedido.vacio", "El pedido no tiene líneas.")
```

El caso de uso valida y persiste; la ruta solo traduce el resultado a HTTP.

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada símbolo público pertenece a la misma responsabilidad.
- [ ] `main.py` no supera 120 líneas ni contiene reglas de negocio.
- [ ] Las rutas no contienen SQL ni reglas; el dominio no conoce HTTP.
- [ ] No hay dependencias circulares ni valores por defecto mutables.

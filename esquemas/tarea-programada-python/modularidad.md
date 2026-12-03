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
| `__main__.py` | — | 120 líneas | Configuración, ejecución y salida |
| `tarea.py` | — | 250 líneas | Orquestación |
| `adaptadores/<sistema>.py` | — | 250 líneas | Un sistema por módulo |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, `__main__.py`, migraciones, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_tareas`, `utilidades_job` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- La tarea mezcla lectura, transformación, escritura y alerta.
- Un adaptador habla con más de un sistema.
- Para entender una parte hay que leer el módulo entero.

## No dividir cuando

- El módulo tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un módulo nuevo con una función de una línea y un único uso.
- Se crea una dependencia circular.
- Se duplican modelos, constantes o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener.

## Funciones

- Una función, un nivel de abstracción: o lee, o calcula, o escribe, o avisa; no las cuatro cosas.
- Máximo 4 parámetros. A partir de ahí, un `dataclass` con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento (`ejecutar(datos, notificar)`): dos funciones o un parámetro con nombre.
- Sin valores por defecto mutables (`def f(x=[])`): usa `None` y crea dentro.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; los efectos (red, SQLite, ficheros) viven en los adaptadores.
- El nombre empieza por verbo: `calcular_periodo`, `leer_facturas`, `registrar_ejecucion`.
- La tarea no conoce el cron; el adaptador no conoce reglas; el dominio no conoce el reloj real.

## Excepciones

Solo para `__init__.py`, configuración, `__main__.py`, migraciones, código generado y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: migracion generada, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: una `tarea.py` de 300 líneas que lee un CSV, valida filas, llama a una API, escribe SQLite, calcula totales, envía un correo y decide el código de salida.

Correcto:

```text
src/mi_tarea/
├─ __main__.py                     # arranque y salida        (~80 líneas)
├─ tarea.py                        # orquesta                  (~100 líneas)
├─ dominio/reglas.py               # calcula                   (~80 líneas)
└─ adaptadores/
   ├─ fuente_datos.py              # lee la entrada            (~70 líneas)
   └─ estado_sqlite.py             # guarda y bloquea          (~90 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de cálculo con escritura.

```python
def procesar(filas, destino, activo, limite, fecha):
    if activo:
        for fila in filas:
            if fila:
                if limite > 0:
                    escribir(destino, fila)
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

```python
from collections.abc import Sequence


def filtrar_filas(filas: Sequence[str], limite: int) -> list[str]:
    return [fila.strip() for fila in filas if fila.strip()][:limite]
```

La escritura se queda en el adaptador; el cálculo, en el dominio.

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada símbolo público pertenece a la misma responsabilidad.
- [ ] `__main__.py` no supera 120 líneas y solo él llama a `sys.exit`.
- [ ] `tarea.py` orquesta, no implementa reglas.
- [ ] Cada adaptador habla con un solo sistema.

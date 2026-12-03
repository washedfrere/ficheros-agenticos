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
| `app.py` | — | 80 líneas | Raíz, tema, ventana y `mainloop` |
| `interfaz/ventana.py` | — | 250 líneas | Composición y eventos |
| Método de widget | — | 40 líneas | Callback o pintado de un componente |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, `app.py`, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_ventanas`, `utilidades_ui` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- Una ventana mezcla composición, eventos y reglas de negocio.
- Un componente tiene más de un `StringVar` o estado propio sin modelo de vista.
- Para entender una parte hay que leer el módulo entero.

## No dividir cuando

- El módulo tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un módulo nuevo con una función de una línea y un único uso.
- Se crea una dependencia circular.
- Se duplican modelos, constantes o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener.

## Funciones

- Una función, un nivel de abstracción: o calcula, o lee, o escribe, o pinta; no las cuatro cosas.
- Máximo 4 parámetros. A partir de ahí, un `dataclass` con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento (`actualizar(datos, refrescar)`): dos funciones o un parámetro con nombre.
- Sin valores por defecto mutables (`def f(x=[])`): usa `None` y crea dentro.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; los efectos (ficheros, red, reloj) viven en los adaptadores y en `app.py`.
- El nombre empieza por verbo: `calcular_total`, `cargar_tareas`, `al_pulsar_guardar`.
- Los callbacks de Tkinter delegan: leen el estado, llaman al caso de uso y actualizan el modelo de vista; no contienen reglas.

## Excepciones

Solo para `__init__.py`, configuración, `app.py`, código generado y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: migracion generada, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: una `ventana.py` de 300 líneas que crea la ventana, valida formularios, consulta un fichero, calcula totales y actualiza la tabla.

Correcto:

```text
src/mi_app/interfaz/
├─ ventana.py                 # composición                 (~120 líneas)
├─ vistas/principal.py        # pantalla principal          (~120 líneas)
├─ componentes/tabla_tareas.py# widget reutilizable         (~80 líneas)
├─ modelos_vista.py           # estado de presentación      (~60 líneas)
└─ tareas.py                  # hilos y cola                (~50 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de cálculo con pintado.

```python
def procesar(ventana, datos, activo, limite, fecha):
    if activo:
        for fila in datos:
            if fila:
                if limite > 0:
                    ventana.insert("", "end", values=fila)
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

```python
from collections.abc import Sequence


def filtrar_filas(filas: Sequence[str], limite: int) -> list[str]:
    return [fila.strip() for fila in filas if fila.strip()][:limite]
```

El pintado de la tabla se queda en el componente; el cálculo, en el dominio o en el modelo de vista.

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada símbolo público pertenece a la misma responsabilidad.
- [ ] `app.py` no supera 80 líneas ni contiene reglas de negocio.
- [ ] Ningún callback contiene reglas de dominio.
- [ ] No hay dependencias circulares ni valores por defecto mutables.

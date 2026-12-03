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
| Símbolos públicos | 1 | 5 | Por módulo; `__init__` reexporta la API |
| `__init__.py` | — | 150 líneas | Solo imports y `__all__` |
| Clase pública | — | 250 líneas | Una responsabilidad |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `utilidades`, `gestor_datos` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- Un módulo público mezcla dos conceptos que la API debería separar.
- La prueba del módulo tiene clases o bloques de temas no relacionados.
- Para entender una parte hay que leer el módulo entero.

## No dividir cuando

- El módulo tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un módulo nuevo con una función de una línea y un único uso.
- Se crea una dependencia circular.
- Se duplican tipos, constantes o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener, y en una librería cada frontera pública es semver.

## Funciones

- Una función, un nivel de abstracción: o valida, o calcula, o transforma; no las tres cosas.
- Máximo 4 parámetros. A partir de ahí, un `dataclass` con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento (`procesar(datos, estricto)`): dos funciones o un parámetro con nombre.
- Sin valores por defecto mutables (`def f(x=[])`): usa `None` y crea dentro.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; sin efectos al importar y sin estado global.
- El nombre empieza por verbo: `formatear_fecha`, `calcular_total`, `validar_rango`.
- La función pública documenta su contrato; la privada puede cambiar sin aviso.

## Excepciones

Solo para `__init__.py`, configuración, código generado y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: tabla generada, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: un módulo `fechas.py` de 300 líneas que parsea, formatea, calcula zonas horarias, lee un fichero de configuración y escribe logs.

Correcto:

```text
src/mi_libreria/
├─ fechas.py                 # API pública de fechas        (~120 líneas)
├─ _interno/
│  ├─ parseo.py              # parseo de formatos           (~80 líneas)
│  └─ zonas.py               # conversión de zonas          (~90 líneas)
└─ tipos.py                  # tipos públicos               (~40 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de cálculo con escritura.

```python
def procesar(fecha, formato, zona, activo, limite):
    if activo:
        for parte in fecha.split("-"):
            if parte:
                if limite > 0:
                    escribir(parte)
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class OpcionesFormato:
    fecha: str
    formato: str


def formatear_fecha(opciones: OpcionesFormato) -> str:
    return parsear(opciones.fecha).strftime(opciones.formato)
```

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada símbolo público pertenece a la misma responsabilidad.
- [ ] `__init__.py` no supera 150 líneas y no implementa.
- [ ] No hay dependencias circulares ni valores por defecto mutables.
- [ ] La API pública no crece sin una razón de contrato.

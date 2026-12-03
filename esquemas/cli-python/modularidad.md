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
| `cli.py` | — | 120 líneas | Parser, despacho y presentación |
| `comandos/<comando>.py` | — | 250 líneas | Un subcomando por módulo |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, `cli.py`, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_comandos`, `utilidades_cli` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- La prueba del módulo tiene clases o bloques de temas no relacionados.
- Un comando mezcla varias operaciones (leer, transformar y escribir) que se pueden encadenar.
- Para entender una parte hay que leer el módulo entero.

## No dividir cuando

- El módulo tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un módulo nuevo con una función de una línea y un único uso.
- Se crea una dependencia circular.
- Se duplican modelos, constantes o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener.

## Funciones

- Una función, un nivel de abstracción: o calcula, o lee, o escribe; no las tres cosas.
- Máximo 4 parámetros. A partir de ahí, un `dataclass` con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento (`procesar(datos, notificar)`): dos funciones o un parámetro con nombre.
- Sin valores por defecto mutables (`def f(x=[])`): usa `None` y crea dentro.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; los efectos (ficheros, red, reloj) viven en los adaptadores y en `cli.py`.
- El nombre empieza por verbo: `calcular_total`, `leer_entrada`, `validar_ruta`.
- El dominio no conoce `argparse`, `sys.argv`, `print` ni el código de salida.

## Excepciones

Solo para `__init__.py`, configuración, `cli.py`, código generado y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: migracion generada, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: un comando `importar.py` de 300 líneas que parsea argumentos, recorre un CSV, normaliza fechas, llama a una API, escribe un informe e imprime el resultado.

Correcto:

```text
src/mi_cli/
├─ cli.py                     # parser y salida             (~90 líneas)
├─ comandos/importar.py       # orquesta la importación     (~80 líneas)
├─ dominio/importacion.py     # normaliza y valida          (~120 líneas)
└─ adaptadores/csv.py         # lee y escribe ficheros      (~70 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de cálculo con escritura.

```python
def procesar(ruta, formato, limite, activo, fecha):
    if activo:
        for linea in leer(ruta):
            if linea:
                if limite > 0:
                    escribir(linea)
```

Función correcta: cálculo puro, una responsabilidad y parámetros con nombre.

```python
from collections.abc import Sequence


def filtrar_lineas(lineas: Sequence[str], limite: int) -> list[str]:
    return [linea.strip() for linea in lineas if linea.strip()][:limite]
```

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada símbolo público pertenece a la misma responsabilidad.
- [ ] `cli.py` no supera 120 líneas y no contiene reglas de negocio.
- [ ] Ningún comando imprime ni llama a `sys.exit`.
- [ ] No hay dependencias circulares ni valores por defecto mutables.

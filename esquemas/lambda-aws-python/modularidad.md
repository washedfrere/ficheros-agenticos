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
| `handler.py` | — | 80 líneas | Entrada, salida y traducción de errores |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, `infra/app.py`, `handler.py` (entrada), código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_pedidos`, `utilidades_pedido` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- La prueba del módulo tiene clases o bloques de temas no relacionados.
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
- Puras por defecto; los efectos (AWS, red, disco) viven en los adaptadores y en el handler.
- El nombre empieza por verbo: `calcular_total`, `cargar_pedido`, `validar_entrada`.
- El dominio no conoce `boto3`, ni variables de entorno, ni el evento de Lambda.

## Excepciones

Solo para `__init__.py`, configuración, `infra/app.py`, código generado, migraciones y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: migracion generada, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: un `handler.py` de 300 líneas que valida el evento, consulta DynamoDB, aplica descuentos, escribe en S3 y construye la respuesta.

Correcto:

```text
src/funciones/procesar_pedido/
├─ handler.py              # entrada y salida              (~60 líneas)
├─ casos_uso.py            # orquesta el caso              (~80 líneas)
└─ adaptadores/
   ├─ pedidos_dynamodb.py  # persistencia                  (~70 líneas)
   └─ informes_s3.py       # escritura de informes         (~50 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de cálculo con escritura.

```python
def procesar(cadena, limite, activo, nombre, fecha):
    if activo:
        for elemento in cadena.split(","):
            if elemento:
                if limite > 0:
                    escribir_en_disco(elemento)
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class OpcionesProcesado:
    texto: str
    limite: int


def extraer_elementos(opciones: OpcionesProcesado) -> list[str]:
    return [
        elemento.strip()
        for elemento in opciones.texto.split(",")
        if elemento.strip()
    ][: opciones.limite]
```

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada símbolo público pertenece a la misma responsabilidad.
- [ ] `handler.py` no supera 80 líneas y no contiene reglas de negocio.
- [ ] No hay dependencias circulares ni valores por defecto mutables.

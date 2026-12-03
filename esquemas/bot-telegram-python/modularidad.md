# Modularidad

Qué decide: cuándo un módulo es demasiado grande, cuándo una función hace demasiado y cuándo se divide. Es donde más se desvía un agente, así que los límites son números, no adjetivos.

## Límites

| Unidad | Mínimo | Máximo | Cómo se mide |
|---|---:|---:|---|
| Módulo | 40 | 250 líneas | Líneas totales, docstrings incluidos |
| Función o método | — | 40 líneas | Del `def` a la última línea del cuerpo |
| Parámetros | — | 4 | Posicionales, por clave y opcionales; un objeto cuenta como uno |
| Anidamiento | — | 3 niveles | `if`/`for`/`while`/`try`/`async with` dentro de una función |
| Complejidad ciclomática | — | 10 | Ramas + 1 (Ruff `C901`) |
| Símbolos públicos | 1 | 5 | Funciones y clases exportadas por módulo |
| `bot.py` | — | 120 líneas | Application, registro y error handler |
| Handler individual | — | 40 líneas | Un evento, una respuesta |
| `manejadores/<tipo>.py` | — | 250 líneas | Un tipo de evento por módulo |
| `conversaciones/<flujo>.py` | — | 250 líneas | Un flujo por módulo |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, `bot.py`, migraciones, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_bot`, `utilidades_telegram` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- Un handler mezcla varios comandos o tipos de evento.
- Una conversación tiene más de un flujo o más de un estado final.
- Un caso de uso mezcla persistencia, llamada a Telegram y reglas.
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
- Sin banderas booleanas que cambian el comportamiento (`procesar(update, notificar)`): dos funciones o un parámetro con nombre.
- Sin valores por defecto mutables (`def f(x=[])`): usa `None` y crea dentro.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; los efectos (Telegram, SQLite, red) viven en los bordes.
- El nombre empieza por verbo: `registrar_usuario`, `manejar_start`, `responder_ayuda`.
- Un handler no contiene reglas; un caso de uso no contiene `Update`; un repositorio no contiene textos.

## Excepciones

Solo para `__init__.py`, configuración, `bot.py`, migraciones, código generado y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: migracion generada, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: un handler de 300 líneas que lee el mensaje, valida el correo, consulta SQLite, llama a una API, formatea la respuesta y gestiona el estado de la conversación.

Correcto:

```text
src/mi_bot/
├─ manejadores/comandos.py         # /start y /ayuda          (~100 líneas)
├─ conversaciones/alta.py          # flujo de alta            (~120 líneas)
├─ aplicacion/casos_uso/registrar_usuario.py  # orquesta    (~80 líneas)
└─ infraestructura/persistencia/sqlite.py     # guarda      (~90 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de cálculo con envío.

```python
async def procesar(update, contexto, datos, activo, limite):
    if activo:
        for fila in datos:
            if fila:
                if limite > 0:
                    await contexto.bot.send_message(update.effective_chat.id, fila)
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

```python
from collections.abc import Sequence


def filtrar_filas(filas: Sequence[str], limite: int) -> list[str]:
    return [fila.strip() for fila in filas if fila.strip()][:limite]
```

El envío se queda en el handler; el cálculo, en el dominio o en el caso de uso.

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada símbolo público pertenece a la misma responsabilidad.
- [ ] `bot.py` no supera 120 líneas ni contiene reglas de negocio.
- [ ] Los handlers no contienen reglas; las conversaciones no contienen SQL.
- [ ] No hay dependencias circulares ni valores por defecto mutables.

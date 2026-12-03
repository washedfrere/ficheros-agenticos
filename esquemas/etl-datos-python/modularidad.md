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
| `pipeline.py` | — | 250 líneas | Orquestación |
| `__main__.py` | — | 120 líneas | Configuración, ejecución y salida |
| Transformación | — | 250 líneas | Una tabla o un concepto por módulo |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, `__main__.py`, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `utilidades_datos`, `gestor_pipeline` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- Una transformación mezcla limpieza, join y agregación.
- Un extractor lee de dos fuentes distintas.
- El pipeline conoce detalles de una API concreta.
- Para entender una parte hay que leer el módulo entero.

## No dividir cuando

- El módulo tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un módulo nuevo con una función de una línea y un único uso.
- Se crea una dependencia circular.
- Se duplican contratos, constantes o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener.

## Funciones

- Una función, un nivel de abstracción: o lee, o limpia, o agrega, o escribe; no las cuatro cosas.
- Máximo 4 parámetros. A partir de ahí, un `dataclass` con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento (`transformar(datos, estricto)`): dos funciones o un parámetro con nombre.
- Sin valores por defecto mutables (`def f(x=[])`): usa `None` y crea dentro.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Transformaciones puras: reciben un DataFrame y devuelven otro; no leen ni escriben.
- Nada de `iterrows` para transformar; se usan operaciones vectorizadas o SQL.
- El nombre empieza por verbo: `limpiar_pedidos`, `calcular_totales`, `escribir_particion`.

## Excepciones

Solo para `__init__.py`, configuración, `__main__.py`, código generado y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: migracion generada, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: una transformación de 300 líneas que lee un CSV, limpia nulos, normaliza fechas, hace un join, agrega por mes, escribe Parquet y registra el resultado.

Correcto:

```text
src/mi_etl/
├─ pipeline.py                     # orquesta                   (~100 líneas)
├─ transformacion/
│  ├─ limpiar_pedidos.py           # nulos y tipos              (~80 líneas)
│  ├─ unir_clientes.py             # join                        (~70 líneas)
│  └─ agregar_mensual.py           # agregación                  (~60 líneas)
└─ carga/parquet.py                # escribe la partición        (~90 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de cálculo con escritura.

```python
def procesar(datos, destino, activo, limite, fecha):
    if activo:
        for fila in datos.iterrows():
            if fila:
                if limite > 0:
                    escribir(destino, fila)
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

```python
def filtrar_activos(datos: pd.DataFrame) -> pd.DataFrame:
    return datos.loc[datos["activo"] & datos["importe_centimos"].gt(0)].copy()
```

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada símbolo público pertenece a la misma responsabilidad.
- [ ] `pipeline.py` orquesta y no transforma.
- [ ] Las transformaciones son puras y no usan `iterrows`.
- [ ] No hay dependencias circulares ni valores por defecto mutables.

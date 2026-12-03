# Modularidad

Qué decide: cuándo un stack o un constructo es demasiado grande, cuándo una función hace demasiado y cuándo se divide. Es donde más se desvía un agente, así que los límites son números, no adjetivos.

## Límites

| Unidad | Mínimo | Máximo | Cómo se mide |
|---|---:|---:|---|
| Módulo | 40 | 250 líneas | Líneas totales, docstrings incluidos |
| Función o método | — | 40 líneas | Del `def` a la última línea del cuerpo |
| Parámetros | — | 4 | Posicionales y opcionales; un objeto cuenta como uno |
| Anidamiento | — | 3 niveles | `if`/`for`/`try`/`with` dentro de una función |
| Complejidad ciclomática | — | 10 | Ramas + 1 (Ruff `C901`) |
| Símbolos públicos | 1 | 5 | Constructos y funciones por módulo |
| `app.py` | — | 120 líneas | Composición |
| Stack | — | 250 líneas | Un dominio por stack |
| Constructo | — | 250 líneas | Un grupo de recursos |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `__init__.py`, configuración, `app.py`, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_infra`, `utilidades_cdk` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El stack supera 250 líneas o mezcla dominios sin relación.
- El constructo crea más de un grupo de recursos con ciclos de vida distintos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- Un constructo repite una política de IAM en varios stacks y debería ser reutilizable.
- Para entender una parte hay que leer el módulo entero.

## No dividir cuando

- El módulo tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un constructo nuevo con un recurso y un `CfnOutput`.
- Se crea una dependencia circular.
- Se duplican props o validaciones para separar.
- Se fragmenta un grupo de recursos que siempre se crea y se destruye junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato y, en CDK, un logical ID.

## Funciones y constructos

- Un constructo recibe props tipadas y crea un grupo coherente de recursos; no decide el entorno.
- Un stack compone constructos y pasa valores del entorno; no implementa recursos concretos.
- Una función auxiliar transforma configuración o calcula nombres; no crea recursos.
- Sin `Any`; las props y los retornos se tipan.
- Sin lógica condicional enterrada: las diferencias por entorno se expresan en configuración y se documentan.
- El nombre del constructo empieza por sustantivo: `AlmacenDatos`, `RedPrivada`, `RolLectura`.
- Los IDs de constructo son estables; un cambio de nombre se trata como cambio de recurso.

## Excepciones

Solo para `__init__.py`, configuración, `app.py`, código generado y fixtures. Se marcan en la cabecera:

```python
# excepcion-modularidad: plantilla generada, no editar a mano
```

Aun con excepción, ningún módulo supera 400 líneas.

## Ejemplo

Incorrecto: un stack `datos.py` de 300 líneas que crea VPC, buckets, roles, funciones, colas y alarmas.

Correcto:

```text
src/mi_infra/
├─ stacks/datos.py                 # compone                     (~120 líneas)
├─ constructos/red.py              # VPC y subredes              (~90 líneas)
├─ constructos/almacen.py          # buckets y ciclo de vida     (~80 líneas)
└─ constructos/permisos.py         # roles mínimos               (~70 líneas)
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de configuración con recursos.

```python
def crear(scope, id, entorno, activo, limite):
    if activo:
        for nombre in entorno:
            if nombre:
                if limite > 0:
                    Bucket(scope, f"Bucket{nombre}")
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class OpcionesAlmacen:
    prefijo: str
    entorno: str


def nombre_bucket(opciones: OpcionesAlmacen) -> str:
    return f"{opciones.prefijo}-{opciones.entorno}".lower()
```

## Verificación

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada stack y constructo se describe con una frase sin «y».
- [ ] Cada constructo tiene props tipadas y una responsabilidad.
- [ ] `app.py` no supera 120 líneas y no crea recursos.
- [ ] Los IDs de constructo son estables y el cambio está documentado.
- [ ] No hay dependencias circulares ni `Any`.

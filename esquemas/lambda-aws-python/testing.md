# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En Lambda se verifica el handler, el dominio y los adaptadores por separado, sin invocar AWS real en la suite principal.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Dominio, casos de uso, handler y adaptadores con dobles |
| Integración | Una minoría | `pruebas/integracion/` | `boto3` con `moto`, colas, tablas y serialización |
| Humo en AWS | Opcional | Cuenta de pruebas | Despliegue real de la función y un evento controlado |

La suite obligatoria es unidad + integración. El humo en AWS se ejecuta antes de un despliegue relevante, no en cada *pull request*.

## Qué se prueba

- Las reglas de dominio y sus bordes: cero, negativo, vacío, límite, `None`, duplicado.
- El handler: validación del evento, llamada al caso de uso, respuesta y traducción de errores.
- Los adaptadores: mapeo entre el modelo y DynamoDB, S3, SQS o HTTP, con `moto` o dobles.
- Los contratos de eventos: API Gateway, SQS, S3 y EventBridge, con fixtures reales anonimizados.
- La idempotencia: dos invocaciones con el mismo identificador no duplican el efecto.
- La configuración: si falta una variable obligatoria, el arranque falla de forma clara.
- CDK: `cdk synth` y aserciones sobre permisos, variables y políticas.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- El runtime de Lambda ni `boto3` internamente.
- El arranque en frío con un test unitario; se mide en AWS, no se simula.
- Detalles privados: se prueba la API pública, no la función auxiliar.
- El texto exacto de los logs, salvo el evento y los campos prohibidos.
- Código generado, tipos y constantes sin lógica.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/dominio/` | 90 % | 85 % |
| `src/funciones/` | 85 % | 80 % |
| `src/` completo | 85 % | 80 % |

Se excluyen `__init__.py`, configuración, `infra/` y código generado. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin red real, sin reloj real y sin aleatoriedad sin semilla.
- Aislada: cada prueba crea su estado; ninguna depende del orden de ejecución.
- Limpieza después de cada prueba: variables de entorno, mocks y temporizadores.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

Los constructores de datos viven en `pruebas/apoyo/constructores.py` y parten de valores por defecto:

```python
def crear_linea(**cambios: object) -> Linea:
    datos = {"producto_id": "producto-1", "precio_centimos": 1_000, "cantidad": 1}
    return Linea(**{**datos, **cambios})
```

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Configuración de pytest:

```toml
[tool.pytest.ini_options]
python_files = ["prueba_*.py"]
python_functions = ["prueba_*"]
testpaths = ["pruebas"]
```

## Ejemplo

```python
from funciones.procesar_pedido.handler import handler
from pruebas.apoyo.constructores import crear_evento_pedido


def prueba_devuelve_error_si_falta_el_pedido() -> None:
    evento = crear_evento_pedido(pedido_id="")

    respuesta = handler(evento, None)

    assert respuesta["codigo"] == "pedido.invalido"


def prueba_procesa_un_pedido_valido() -> None:
    evento = crear_evento_pedido(pedido_id="pedido-1")

    respuesta = handler(evento, None)

    assert respuesta["pedido_id"] == "pedido-1"
```

## Integración con AWS

- `moto` simula DynamoDB, S3, SQS y Secrets Manager; se activa con un fixture de sesión.
- Cada prueba usa nombres de recursos únicos para no colisionar.
- No se usan credenciales reales; `moto` intercepta el cliente.
- Las pruebas de CDK usan `aws_cdk.assertions` y comprueban permisos y variables, no el texto del template completo.
- Si una integración no se puede simular, se marca `@pytest.mark.integracion` y se ejecuta en el pipeline con credenciales de pruebas.

## Comandos

```bash
uv run pytest
uv run pytest --cov
uv run cdk synth
```

La CI ejecuta pruebas y cobertura; un fallo bloquea la fusión. `cdk synth` se ejecuta en el mismo pipeline para detectar permisos o recursos inválidos.

## Protocolo ante un bug

1. Escribir una prueba que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa.
4. Dejar la prueba en el repositorio: es la documentación del fallo.

## Verificación

- [ ] Las reglas de dominio y sus bordes tienen prueba.
- [ ] El handler tiene prueba de entrada, salida y error.
- [ ] Los adaptadores tienen prueba con `moto` o dobles.
- [ ] La idempotencia y la configuración tienen prueba.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

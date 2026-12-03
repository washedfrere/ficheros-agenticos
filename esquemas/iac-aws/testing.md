# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En CDK se verifica la plantilla sintetizada, los permisos y las políticas; no se despliega en una cuenta real durante la suite.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Constructos y stacks con assertions |
| Snapshots | Una minoría | `pruebas/snapshots/` | Plantilla completa revisada |
| Integración | Una minoría | `pruebas/integracion/` | `cdk synth` y `cdk diff` por entorno |

La suite obligatoria es unidad + snapshots. La integración se ejecuta antes de desplegar.

## Qué se prueba

- Los recursos creados: tipo, cantidad y propiedades clave.
- Las políticas IAM: acciones y recursos concretos, sin `*` injustificado.
- El cifrado, el bloqueo público y la retención de datos.
- Los tags obligatorios en los recursos.
- Los `CfnOutput` y los ARN expuestos.
- Las diferencias por entorno: dev y prod no comparten retención ni tamaños.
- Los security groups y las subredes privadas.
- Las alarmas, los logs y la retención.
- Los IDs de constructo estables (un cambio se ve en el snapshot).
- Cada bug, con una aserción que falle antes de arreglarlo y quede después.

## Qué no se prueba

- El despliegue real ni CloudFormation en una cuenta.
- Los internals de CDK o de jsii.
- El coste exacto; se estima aparte.
- El contenido completo de una plantilla en cada test; para eso está el snapshot revisado.
- Detalles privados: se prueba la API pública del constructo.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/<paquete>/constructos/` | 90 % | 85 % |
| `src/<paquete>/stacks/` | 80 % | 75 % |
| `src/<paquete>/configuracion.py` | 90 % | 85 % |
| `src/` completo | 80 % | 75 % |

Se excluyen `__init__.py`, `app.py` y código generado. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin cuenta, sin red y sin credenciales.
- Aislada: cada prueba crea su `App`/`Stack` y no depende del orden.
- Limpieza después de cada prueba: `cdk.out` temporal y mocks.
- Datos sintéticos; nunca cuentas o ARN reales en los fixtures.

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/`.
- Snapshots `pruebas/snapshots/<stack>.json`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.

## Ejemplo

```python
from aws_cdk import App, Stack
from aws_cdk.assertions import Match, Template

from constructos.almacen import AlmacenDatos


def prueba_bucket_cifrado_y_privado() -> None:
    app = App()
    stack = Stack(app, "Prueba")
    AlmacenDatos(stack, "Almacen", entorno="dev")

    plantilla = Template.from_stack(stack)

    plantilla.has_resource_properties(
        "AWS::S3::Bucket",
        {"BucketEncryption": Match.any_value(), "PublicAccessBlockConfiguration": Match.any_value()},
    )
```

## Assertions y snapshots

- Se usa `Template.from_stack` y `has_resource_properties`; no se compara el JSON a mano.
- Las assertions comprueban lo que importa: cifrado, permisos, retención y tags.
- El snapshot se revisa y se actualiza a propósito cuando cambia la plantilla; un cambio inesperado se investiga.
- Un snapshot no sustituye una assertion: el snapshot detecta cambios, la assertion verifica la intención.
- Los snapshots no contienen cuentas reales ni secretos.

## Integración

- `npx cdk synth` se ejecuta para `dev` y `prod`; un fallo bloquea la fusión.
- `npx cdk diff` se revisa en el PR; no se aplica sin revisión.
- El synth no requiere credenciales si la cuenta y la región están en configuración; si las requiere, se usa un rol de CI.
- El despliegue real se hace fuera de la suite, con aprobación y en `dev` primero.

## Comandos

```bash
uv run pytest
uv run pytest --cov
npx cdk synth
npx cdk diff
uv build
```

La CI ejecuta pruebas, cobertura, synth y diff; un fallo bloquea la fusión y el despliegue.

## Protocolo ante un bug

1. Escribir una assertion que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa y el synth de ambos entornos.
4. Revisar el `cdk diff` y actualizar el snapshot solo si el cambio es intencionado.

## Verificación

- [ ] Los recursos, políticas y retenciones tienen assertion.
- [ ] Los tags y los outputs están cubiertos.
- [ ] Los snapshots se revisan y no contienen secretos.
- [ ] `cdk synth` pasa para dev y prod.
- [ ] `cdk diff` se revisa antes de desplegar.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas no requieren una cuenta real.

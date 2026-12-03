# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Una infraestructura CDK tiene cuatro piezas separadas: la **app** que compone, los **stacks** por entorno o dominio, los **constructos** reutilizables y la **configuración** validada. El CLI de CDK (Node) sintetiza; el estado vive en CloudFormation y en el bootstrap de CDK, no en el repositorio.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ pyproject.toml
├─ uv.lock
├─ cdk.json                         # entrada de la app para el CLI
├─ .env.example                     # nombres y valores inocuos, sin secretos
├─ src/
│  └─ <paquete>/
│     ├─ __init__.py
│     ├─ app.py                     # compone entornos y stacks
│     ├─ configuracion.py           # entornos TOML validados
│     ├─ entornos/
│     │  ├─ dev.toml                # cuenta, región, tamaños
│     │  └─ prod.toml
│     ├─ stacks/
│     │  ├─ datos.py                # un dominio por stack
│     │  ├─ ia.py
│     │  └─ automatizacion.py
│     ├─ constructos/               # piezas reutilizables
│     │  ├─ red.py
│     │  ├─ almacen.py
│     │  └─ permisos.py
│     └─ comun/                     # funciones puras y tipos
├─ pruebas/
│  ├─ unidad/                       # assertions sobre constructs
│  ├─ snapshots/                    # plantillas sintetizadas
│  ├─ integracion/                  # synth y diff
│  └─ apoyo/
├─ scripts/                         # automatización de desarrollo
├─ docs/
│  └─ adr/                          # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/      # copia de referencia; no se aplica
```

`cdk.out/` es salida del CLI y no se versiona. `cdk.context.json` solo se versiona si su contenido es estable y no sensible.

### Variante de un solo entorno

Si el proyecto solo tiene `dev`, se mantiene `entornos/dev.toml` y `app.py` crea un stack por dominio. No se crean stacks vacíos para `prod` hasta que exista.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/paquete/constructos/red.py` = 3) |
| Profundidad en `pruebas/` | 4 niveles |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `app.py` | 120 líneas; compone, no define recursos |
| Stack | 250 líneas; un dominio por stack |
| Constructo | 250 líneas; un grupo de recursos |
| Función | 40 líneas |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/<paquete>/app.py` | Lectura de entorno, stacks y tags | Recursos concretos |
| `src/<paquete>/configuracion.py` | Modelos de entorno y validación | Secretos, ARNs de cuentas reales |
| `src/<paquete>/entornos/` | Cuenta, región, tamaños y flags por entorno | Credenciales |
| `src/<paquete>/stacks/` | Un stack por dominio o entorno | Constructos reutilizables |
| `src/<paquete>/constructos/` | VPC, buckets, colas, roles, funciones | Stacks |
| `src/<paquete>/comun/` | Funciones puras y tipos | Recursos CDK |
| `pruebas/unidad/` | Assertions sobre un constructo | Cuenta real |
| `pruebas/snapshots/` | Plantillas sintetizadas revisadas | Secretos |
| `pruebas/integracion/` | `cdk synth` y `cdk diff` | Despliegue automático |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |

## Dirección de dependencias

- `comun/` no importa de `stacks/`, `constructos/` ni `app.py`.
- `constructos/` importa de `comun/` y de `aws-cdk-lib`; no importa stacks ni app.
- `stacks/` importa de `constructos/` y `comun/`; no importa `app.py`.
- `configuracion.py` importa de `comun/` y de TOML; no importa CDK.
- `app.py` importa configuración, stacks y tags; es el único que crea la `App`.
- `pruebas/` puede importar de todo, pero las de constructos no despliegan.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de CDK

- **Cuenta y región** se leen del entorno o del contexto; nunca se hardcodean en un stack.
- **Un stack por entorno o dominio**; si un stack mezcla datos, red y aplicaciones sin relación, se parte.
- **Constructos reutilizables** con props tipadas; el stack decide los valores, el constructo los recursos.
- **IDs estables:** renombrar un constructo cambia el logical ID y puede recrear recursos; se hace con un plan y `cdk diff`.
- **RemovalPolicy explícita** en buckets, tablas y colas; `RETAIN` por defecto en datos, `DESTROY` solo en dev con motivo.
- **Tags** obligatorios: proyecto, entorno, propietario y coste; se aplican en la app.
- **Sin secretos en synth:** los valores se pasan por Secrets Manager o SSM, no por contexto ni parámetros en claro.
- **Sin `CfnResource` crudo** si hay un constructo L2/L3; si se usa, se documenta el motivo.
- **Bootstrap y estado:** `cdk bootstrap` por cuenta/región; el estado no se versiona.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por un constructo con nombre o por `comun/` con un módulo por responsabilidad.

`comun/` es la única excepción y tiene límites: solo funciones puras, cada módulo nombrado por lo que hace y como máximo cinco ficheros. Si crece, se convierte en dominio.

## Ejemplo

Correcto:

```text
src/mi_infra/
├─ app.py
├─ configuracion.py
├─ entornos/dev.toml
├─ stacks/datos.py
└─ constructos/almacen.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/mi_infra/stacks/datos.py` con cuenta hardcodeada | Cuenta y región van en configuración |
| `src/mi_infra/constructos/almacen.py` importando un stack | El constructo no conoce el stack |
| `src/mi_infra/app.py` con un bucket | La app compone, no define recursos |
| `cdk.out/` versionado | Es salida del CLI |
| `src/mi_infra/entornos/prod.toml` con un token | La configuración no lleva secretos |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] `app.py` compone y no define recursos.
- [ ] Ningún stack hardcodea cuenta, región o secreto.
- [ ] `cdk.out/` está ignorado y el bootstrap está documentado.

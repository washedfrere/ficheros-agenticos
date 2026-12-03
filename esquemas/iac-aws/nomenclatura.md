# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el stack; en CDK, además, el ID de un constructo se convierte en un logical ID y un cambio de nombre puede recrear recursos.

## Idioma

- Identificadores, clases, props, etiquetas y documentación: **español**.
- Nombres de AWS, CDK y la biblioteca estándar conservan su forma original: `Stack`, `Construct`, `Bucket`, `Vpc`, `Role`, `RemovalPolicy`, `CfnOutput`.
- Prohibido mezclar idiomas en un mismo identificador: `get_cuenta`, `bucket_list` y `createStack` son incorrectos.
- Sin tildes ni `ñ` en identificadores ni rutas: `anio`, `numero`, `senal`, `diseno`. En descripciones y etiquetas visibles, ortografía completa.

## Ficheros y carpetas

- `snake_case` para módulos: `almacen.py`, `red.py`, `permisos.py`.
- Un stack por dominio en `stacks/`: `datos.py`, `ia.py`, `automatizacion.py`.
- Un constructo por grupo de recursos en `constructos/`: `almacen.py`, `cola.py`.
- Un entorno por fichero TOML en `entornos/`: `dev.toml`, `prod.toml`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `app.py` | Composición de entornos y stacks |
| `configuracion.py` | Modelos y validación de entorno |
| `stacks/<dominio>.py` | Un stack por dominio |
| `constructos/<grupo>.py` | Un grupo de recursos |
| `entornos/<entorno>.toml` | Cuenta, región y tamaños |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |
| `prueba_stack_<dominio>.py` | Assertions de un stack |

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Stack | `PascalCase` + `Stack` | `DatosDevStack` |
| Constructo | `PascalCase`, sustantivo | `AlmacenDatos` |
| Props | `PascalCase` + `Props` | `AlmacenDatosProps` |
| Función | `snake_case`, verbo | `nombre_bucket` |
| Constante | `UPPER_SNAKE_CASE` | `PUERTO_HTTPS` |
| Recurso lógico | `PascalCase` | `BucketCrudo` |
| Etiqueta | `PascalCase` en español | `Proyecto`, `Entorno` |
| Clave TOML | `snake_case` | `cuenta`, `region` |
| Variable de entorno | `CDK_` + `UPPER_SNAKE` | `CDK_ENTORNO` |
| Bucket | minúsculas, `kebab-case` | `mi-proyecto-datos-dev` |
| Rol IAM | `PascalCase` + `Rol` | `RolLecturaDatos` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `arn`, `vpc`, `iam`, `s3`, `kms`, `rds`, `sqs`, `sns`, `api`, `cdk`, `az`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res` están prohibidas.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_publico`, no `privado` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `nombre_bucket`, no `hacer_nombre`.
- Singular para un elemento, plural para una colección: `bucket` / `buckets`; `cola` / `colas`.
- La unidad va en el nombre cuando no es obvia: `tamano_gb`, `tiempo_ms`, `puerto`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_buckets`, `obj_rol`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases, solo la primera letra del acrónimo: `ClienteHttp`, `VpcPrivada`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.

## Stacks y constructos

- El stack lleva el dominio y el entorno: `DatosDevStack`, `IaProdStack`; el sufijo de entorno evita colisiones.
- El constructo lleva el sustantivo del grupo: `AlmacenDatos`, `RedPrivada`, `ColaEventos`.
- El ID del constructo es estable y descriptivo: `BucketCrudo`, no `Bucket1`.
- Un cambio de ID se trata como cambio de recurso: se documenta y se revisa con `cdk diff`.
- Los recursos físicos llevan nombre solo si es necesario; si no, CloudFormation genera uno estable.
- Los nombres físicos incluyen proyecto, entorno y función: `mi-proyecto-datos-dev`.
- Las etiquetas son las mismas en todos los stacks: `Proyecto`, `Entorno`, `Propietario`, `Coste`.

## Seguridad y permisos

- Los roles llevan el verbo y el recurso: `RolLecturaDatos`, `RolEscrituraCola`.
- Las políticas no usan `*` en recurso ni acción; si es imprescindible, se documenta y se acota por condición.
- Los secretos se referencian por nombre o ARN; no se escriben en el código ni en TOML.
- Los buckets y colas llevan `RemovalPolicy` explícita; el nombre lo dice: `retenido`, `temporal`.
- Las variables de entorno de una Lambda se nombran en `UPPER_SNAKE` y se documentan.

## Glosario

| Término | Definición |
|---|---|
| `stack` | Unidad de despliegue de CloudFormation |
| `constructo` | Grupo reutilizable de recursos |
| `entorno` | Cuenta/región y configuración de despliegue |
| `logical ID` | Identificador que CloudFormation usa para el recurso |
| `drift` | Diferencia entre la plantilla y el recurso real |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/`.
- Snapshots en `pruebas/snapshots/` con nombre por stack: `datos_dev.json`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Las assertions usan el nombre del constructo y el recurso esperado.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `DatosDevStack` | `Stack1` | Sin dominio ni entorno |
| `AlmacenDatos` | `BucketManager` | Sufijo genérico |
| `RolLecturaDatos` | `Role` | Sin intención |
| `mi-proyecto-datos-dev` | `MyBucket` | Formato físico |
| `Proyecto` | `project` | Idioma de etiqueta |
| `nombre_bucket` | `getBucketName` | Idioma |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Stacks con dominio y entorno; constructos con sustantivo.
- [ ] IDs de constructo estables y documentados.
- [ ] Etiquetas y nombres físicos siguen la convención.
- [ ] Los roles no usan `*` sin justificación.
- [ ] Cada término de dominio nuevo está en el glosario.

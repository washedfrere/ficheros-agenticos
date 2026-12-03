# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; es la palanca principal de reconocimiento rápido al inspeccionar un proyecto.

## Idioma

- Identificadores, módulos, carpetas, docstrings y comentarios: **español**.
- Nombres de AWS, `boto3`, SDKs y estándares conservan su forma original: `handler`, `boto3`, `S3`, `DynamoDB`, `SQS`, `ARN`, `AWS_REGION`.
- Prohibido mezclar idiomas en un mismo identificador: `get_pedido`, `pedido_list` y `fetch_pedidos` son incorrectos.
- Sin tildes ni `ñ` en identificadores ni rutas: `anio`, `numero`, `senal`, `diseno`. En documentación, ortografía completa.

## Ficheros y carpetas

- `snake_case`, minúsculas, sin espacios: `procesar_pedido.py`, `formatear_fecha.py`.
- Carpeta de la función con el nombre de la acción en `snake_case`: `funciones/procesar_pedido/`.
- Paquete de dominio en plural; los módulos llevan el nombre de su contenido: `dominio/pedidos/modelos.py` y `dominio/pedidos/reglas.py`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `handler.py` | Entrada de la función Lambda; nombre de plataforma |
| `casos_uso.py` | Orquestación de la función |
| `modelos.py` | `dataclass` y tipos de dominio, entrada o salida |
| `reglas.py` | Reglas puras del dominio |
| `adaptadores/<servicio>.py` | Integración con un servicio: `pedidos_dynamodb.py` |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |
| `conftest.py` | Fixtures de pytest; nombre de plataforma |

- No se combinan sufijos: `pedido_modelos_y_reglas.py` es incorrecto; se separan.

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `snake_case`, sustantivo | `total_pedido` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_LINEAS` |
| Función | `snake_case`, verbo | `calcular_total` |
| Booleano | `es_` / `hay_` / `tiene_` / `puede_` | `es_visible`, `hay_errores` |
| Clase | `PascalCase`, sustantivo | `RepositorioPedidos` |
| Tipo alias | `PascalCase` | `IdPedido` |
| Variable de entorno | `UPPER_SNAKE_CASE` | `TABLA_PEDIDOS` |
| Función de prueba | `prueba_` + comportamiento | `prueba_devuelve_cero_si_vacia` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `aws`, `s3`, `sqs`, `sns`, `json`, `http`, `uuid`, `iam`, `arn`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res` están prohibidas.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_valido`, no `invalido` como booleano.
- La función de entrada de Lambda se llama `handler` por convención de plataforma; es la única excepción a la regla del verbo en español.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `cargar_pedidos`, no `hacer_fetch`.
- Singular para un elemento, plural para una colección: `pedido` / `pedidos`; `linea` / `lineas`.
- La unidad va en el nombre cuando no es obvia: `tiempo_ms`, `tamano_bytes`, `precio_centimos`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_lineas`, `obj_pedido`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos para describir el comportamiento.
- En clases, solo la primera letra del acrónimo: `HttpCliente`, `UrlPedido`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.
- Los nombres de `boto3` y de los eventos AWS se quedan en inglés en la frontera; se traducen a modelos en español al entrar al dominio.

## Glosario

Se amplía con cada término de dominio que aparezca.

| Término | Definición |
|---|---|
| `funcion` | Una Lambda desplegable, con su handler y su rol |
| `evento` | Payload que recibe la Lambda; puede ser de API Gateway, SQS, S3 o directo |
| `pedido` | Conjunto de líneas con un cliente y un estado |
| `linea` | Unidad mínima de un pedido: producto, cantidad e importe |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin nombres técnicos: `prueba_aplica_descuento_del_10_por_ciento`, no `prueba_3`.
- Los eventos de ejemplo viven en `pruebas/apoyo/eventos/<caso>.json`.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `calcular_total_pedido` | `calc_tot` | Abreviatura |
| `es_visible` | `visible` | Booleano sin prefijo |
| `RepositorioPedidos` | `PedidoRepoImpl` | Sufijo y abreviatura |
| `procesar_pedido.py` | `procesarPedido.py` | Formato de módulo |
| `prueba_devuelve_cero_si_vacia` | `test_3` | Nombre de prueba |
| `precio_centimos` | `precio` | Unidad implícita |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Módulos y carpetas en `snake_case`, con el sufijo correcto.
- [ ] Booleanos con prefijo y en positivo; funciones con verbo.
- [ ] Clases sin prefijo `I` ni sufijos `Impl`, `Manager` o `Helper`.
- [ ] Cada término de dominio nuevo está en el glosario.

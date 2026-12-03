# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; en datos, además, el nombre de la tabla, la columna y la partición son parte del contrato con quien consulta.

## Idioma

- Identificadores, módulos, columnas, tablas y documentación: **español**.
- Nombres de pandas, DuckDB, Parquet y estándares conservan su forma original: `DataFrame`, `read_parquet`, `SQL`, `Parquet`, `dtype`, `Timestamp`.
- Prohibido mezclar idiomas en un mismo identificador: `get_pedidos`, `pedidos_df` y `load_data` son incorrectos.
- Sin tildes ni `ñ` en identificadores, tablas, columnas ni rutas: `anio`, `numero`, `senal`, `diseno`. En los textos visibles, ortografía completa.

## Ficheros y carpetas

- `snake_case`, minúsculas, sin espacios: `limpiar_pedidos.py`, `cargar_parquet.py`.
- Una fase por carpeta: `extraccion/`, `transformacion/`, `carga/`.
- Un módulo por tabla o concepto: `pedidos.py`, `clientes.py`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `__main__.py` | Arranque, configuración y salida |
| `pipeline.py` | Orquestación de fases |
| `extraccion/<fuente>.py` | Lectura de una fuente |
| `transformacion/<accion>.py` | Una transformación |
| `carga/<destino>.py` | Escritura en un almacén |
| `dominio/contratos.py` | Esquema esperado por tabla |
| `dominio/calidad.py` | Comprobaciones y cuarentena |
| `sql/<fase>/<consulta>.sql` | Consulta versionada |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `snake_case`, sustantivo | `pedidos_limpios` |
| DataFrame | nombre del contenido, sin `df` | `pedidos`, `clientes` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_NULOS` |
| Función | `snake_case`, verbo | `limpiar_pedidos` |
| Booleano | `es_` / `hay_` / `tiene_` / `puede_` | `es_valido`, `hay_duplicados` |
| Clase de contrato | `PascalCase` + `Contrato` | `ContratoPedidos` |
| Tabla | plural, `snake_case` | `pedidos`, `clientes` |
| Columna | `snake_case`, unidad al final | `importe_centimos`, `fecha_alta` |
| Partición | `clave=valor` | `anio=2026/mes=12/dia=03` |
| Metadato | prefijo `_` | `_origen`, `_lote`, `_cargado_en` |
| Clave de ejecución | fecha ISO o lote | `2026-12-03`, `lote-123` |
| Variable de entorno | `ETL_` + `UPPER_SNAKE` | `ETL_RUTA_DATOS` |
| Check de calidad | `tabla.motivo` | `pedidos.sin_duplicados` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `json`, `sql`, `csv`, `parquet`, `etl`, `utc`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res`, `df` están prohibidas; se escribe `pedidos`, no `df`.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_valido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `leer_pedidos`, no `hacer_select`.
- Singular para un elemento, plural para una colección: `pedido` / `pedidos`; `linea` / `lineas`.
- La unidad va en el nombre cuando no es obvia: `importe_centimos`, `duracion_ms`, `tamano_bytes`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_pedidos`, `obj_cliente`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases, solo la primera letra del acrónimo: `ClienteHttp`, `UrlBase`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.

## Tablas, columnas y particiones

- Tablas en plural, `snake_case`, sin prefijo de entorno: `pedidos`, no `t_pedidos`.
- Columnas en `snake_case`; la unidad forma parte del nombre: `importe_centimos`, `peso_gramos`.
- Fechas con sufijo claro: `fecha_alta`, `fecha_baja`, `actualizado_en`; en UTC.
- Booleanos como `es_activo`, `tiene_descuento`; nunca `0/1` sin contrato.
- Claves primarias y foráneas con `_id`: `pedido_id`, `cliente_id`.
- Particiones con `clave=valor`: `anio=2026/mes=12/dia=03`; los valores van en UTC.
- Metadatos con prefijo `_`: `_origen`, `_lote`, `_cargado_en`; no se mezclan con columnas de negocio.
- Una columna nueva es un cambio de contrato: se versiona y se anuncia.

## Configuración

- Las claves de `config/pipeline.toml` usan `snake_case`: `ruta_origen`, `tabla_destino`, `ventana_dias`.
- Las variables de entorno usan `ETL_`: `ETL_RUTA_DATOS`, `ETL_URL_API`.
- Los secretos no se escriben en el TOML ni en el código; se leen del entorno.
- La configuración se valida al arrancar; si falta una clave, el proceso falla con `2`.

## Glosario

| Término | Definición |
|---|---|
| `bronce` | Capa cruda e inmutable de lo extraído |
| `plata` | Capa limpia, tipada y conformada |
| `oro` | Capa modelada para consulta |
| `contrato` | Esquema esperado de una tabla: columnas, tipos y reglas |
| `cuarentena` | Filas que no cumplen el contrato y se apartan con motivo |
| `lote` | Conjunto de filas de una ejecución |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/`.
- Las pruebas de contrato viven en `pruebas/unidad/prueba_contratos.py`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Los fixtures se nombran por el caso: `pedidos_con_nulos.csv`.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `pedidos_limpios` | `df` | Abreviatura |
| `importe_centimos` | `amount` | Idioma y unidad |
| `limpiar_pedidos` | `clean` | Verbo y contexto |
| `pedidos.sin_duplicados` | `check1` | Check sin nombre |
| `anio=2026/mes=12` | `2026-12` | Partición sin clave |
| `ETL_RUTA_DATOS` | `DATA_PATH` | Prefijo e idioma |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Tablas en plural y columnas en `snake_case` con unidad cuando aplica.
- [ ] Particiones con `clave=valor` y metadatos con prefijo `_`.
- [ ] Las claves de configuración y entorno siguen la convención.
- [ ] Cada término de dominio nuevo está en el glosario.

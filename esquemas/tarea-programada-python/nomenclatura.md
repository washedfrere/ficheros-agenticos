# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; en una tarea programada, además, la clave de ejecución y el código de salida son parte del contrato con el scheduler.

## Idioma

- Identificadores, módulos, tablas, docstrings y comentarios: **español**.
- Nombres de cron, GitHub Actions, SQLite y la biblioteca estándar conservan su forma original: `schedule`, `cron`, `workflow_dispatch`, `WAL`, `UTC`, `PRAGMA`.
- Prohibido mezclar idiomas en un mismo identificador: `get_datos`, `datos_list` y `fetch_filas` son incorrectos.
- Sin tildes ni `ñ` en identificadores, tablas ni rutas: `anio`, `numero`, `senal`, `diseno`. En los textos visibles, ortografía completa.

## Ficheros y carpetas

- `snake_case`, minúsculas, sin espacios: `fuente_datos.py`, `calcular_periodo.py`.
- El paquete usa el nombre del producto en `snake_case`: `mi_tarea/`.
- Un adaptador por sistema en `adaptadores/`: `estado_sqlite.py`, `alertas.py`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `__main__.py` | Arranque, configuración, ejecución y salida |
| `tarea.py` | Orquestación del trabajo |
| `dominio/modelos.py` | `dataclass` y tipos |
| `dominio/reglas.py` | Reglas puras |
| `dominio/puertos.py` | Protocolos que implementa infraestructura |
| `adaptadores/estado_sqlite.py` | Claves, bloqueo y resultados |
| `adaptadores/fuente_datos.py` | Entrada de datos |
| `adaptadores/alertas.py` | Aviso de fallo |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |
| `conftest.py` | Fixtures de pytest; nombre de plataforma |

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `snake_case`, sustantivo | `total_filas` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_REINTENTOS` |
| Función | `snake_case`, verbo | `calcular_periodo` |
| Booleano | `es_` / `hay_` / `tiene_` / `puede_` | `hay_cambios`, `es_reintentable` |
| Clase de dominio | `PascalCase`, sustantivo | `Ejecucion` |
| Repositorio | `PascalCase` + `Repositorio` | `RepositorioEjecuciones` |
| Clave de ejecución | `clave_ejecucion` | `2026-12-03` |
| Código de salida | `UPPER_SNAKE_CASE` | `EXITO`, `ERROR`, `REINTENTAR` |
| Tabla SQLite | plural, `snake_case` | `ejecuciones`, `bloqueos` |
| Variable de entorno | `UPPER_SNAKE` con prefijo | `TAREA_RUTA_BASE_DATOS` |
| Evento de registro | `recurso.accion` | `tarea.inicio`, `tarea.fin` |
| Workflow | `kebab-case` | `tarea.yml` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `json`, `sql`, `utc`, `cron`, `ttl`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res`, `db` están prohibidas; se escribe `base_datos`.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_valido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `leer_filas`, no `hacer_select`.
- Singular para un elemento, plural para una colección: `fila` / `filas`; `ejecucion` / `ejecuciones`.
- La unidad va en el nombre cuando no es obvia: `tiempo_ms`, `tamano_bytes`, `precio_centimos`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_filas`, `obj_ejecucion`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases, solo la primera letra del acrónimo: `ClienteHttp`, `UrlBase`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.

## Claves y códigos

- La clave de ejecución es estable para la ventana: `2026-12-03`, `2026-12` o `lote-123`.
- La clave se calcula en UTC, nunca con la hora local del servidor.
- Los códigos de salida tienen nombre y valor fijo: `EXITO = 0`, `ERROR = 1`, `CONFIGURACION = 2`, `REINTENTAR = 75`.
- Los eventos de registro usan `recurso.accion` y no frases: `tarea.inicio`, `tarea.error`, `alerta.enviada`.
- Los reintentos se numeran desde 1 y se registran con el número y el motivo, sin datos personales.
- El bloqueo se nombra por recurso: `bloqueo:facturas`, no `lock1`.

## Glosario

| Término | Definición |
|---|---|
| `ejecucion` | Una corrida del proceso, con su clave y su resultado |
| `clave_ejecucion` | Identificador estable de la ventana de trabajo |
| `bloqueo` | Marca que impide dos ejecuciones simultáneas |
| `reintento` | Nueva corrida tras un fallo temporal |
| `ventana` | Periodo que cubre la ejecución: día, mes o lote |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de tiempo fijan el reloj y comprueban la clave: `prueba_calcula_clave_en_utc`.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `calcular_clave_ejecucion` | `calcKey` | Idioma y abreviatura |
| `adquirir_bloqueo` | `lock` | Nombre genérico |
| `es_reintentable` | `retry` | Booleano sin prefijo |
| `ejecuciones` | `runs` | Idioma |
| `TAREA_RUTA_BASE_DATOS` | `DB_PATH` | Prefijo e idioma |
| `tarea.inicio` | `START` | Evento sin contexto |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Módulos y carpetas en `snake_case`; tablas en plural.
- [ ] Claves de ejecución en UTC y códigos de salida con nombre.
- [ ] Clases sin prefijo `I` ni sufijos `Impl`, `Manager` o `Helper`.
- [ ] Cada término de dominio nuevo está en el glosario.

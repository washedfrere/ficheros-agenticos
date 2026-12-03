# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; en una API, además, la ruta y el campo JSON son parte del contrato público.

## Idioma

- Identificadores, módulos, rutas, campos JSON, docstrings y comentarios: **español**.
- Nombres de HTTP, FastAPI, SQLAlchemy, PostgreSQL y estándares conservan su forma original: `GET`, `POST`, `HTTPException`, `Session`, `select`, `JSON`, `UTC`.
- Prohibido mezclar idiomas en un mismo identificador: `get_pedido`, `pedido_list` y `fetch_pedidos` son incorrectos.
- Sin tildes ni `ñ` en identificadores, rutas ni campos: `anio`, `numero`, `senal`, `diseno`. En documentación, ortografía completa.

## Ficheros y carpetas

- `snake_case`, minúsculas, sin espacios: `crear_pedido.py`, `pedidos_sqlalchemy.py`.
- Un router por recurso en `api/rutas/<recurso>.py`: `pedidos.py`.
- Un caso de uso por acción en `aplicacion/casos_uso/`: `crear_pedido.py`.
- Un repositorio por agregado en `infraestructura/repositorios/`: `pedidos_sqlalchemy.py`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `main.py` | Fábrica de la app, routers y manejadores |
| `configuracion.py` | Settings y validación del entorno |
| `api/esquemas.py` | Contratos Pydantic de entrada y salida |
| `api/rutas/<recurso>.py` | Router de un recurso |
| `api/dependencias.py` | Sesión, usuario y paginación |
| `api/errores.py` | problem+json y traducción de excepciones |
| `aplicacion/casos_uso/<accion>.py` | Un caso de uso |
| `infraestructura/repositorios/<agregado>_sqlalchemy.py` | Persistencia |
| `dominio/puertos.py` | Protocolos que implementa infraestructura |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |
| `conftest.py` | Fixtures de pytest; nombre de plataforma |

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `snake_case`, sustantivo | `total_pedidos` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_LIMITE` |
| Función | `snake_case`, verbo | `crear_pedido` |
| Booleano | `es_` / `hay_` / `tiene_` / `puede_` | `es_visible`, `hay_errores` |
| Clase de dominio | `PascalCase`, sustantivo | `Pedido` |
| Contrato de entrada | `PascalCase` + `Crear` / `Actualizar` | `PedidoCrear` |
| Contrato de salida | `PascalCase` + `Respuesta` | `PedidoRespuesta` |
| Modelo SQLAlchemy | `PascalCase` + `Tabla` | `PedidoTabla` |
| Repositorio | `PascalCase` + `Repositorio` | `RepositorioPedidos` |
| Variable de entorno | `UPPER_SNAKE` con prefijo | `API_DATABASE_URL` |
| Ruta | sustantivo plural, `kebab-case` | `/api/v1/pedidos` |
| Parámetro de ruta | `snake_case` + `_id` | `{pedido_id}` |
| Parámetro de consulta | `snake_case` | `limite`, `desplazamiento` |
| Código de error | `recurso.motivo` | `pedido.no_encontrado` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `http`, `json`, `sql`, `utc`, `uuid`, `jwt`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res`, `db` están prohibidas; se escribe `base_datos`.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_valido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `listar_pedidos`, no `hacer_select`.
- Singular para un elemento, plural para una colección: `pedido` / `pedidos`; `linea` / `lineas`.
- La unidad va en el nombre cuando no es obvia: `tiempo_ms`, `tamano_bytes`, `precio_centimos`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_pedidos`, `obj_pedido`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases, solo la primera letra del acrónimo: `ClienteHttp`, `UrlBase`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.
- Los nombres de SQLAlchemy y FastAPI se conservan en inglés; los del proyecto, en español.

## Rutas y contrato JSON

- Prefijo `/api/v1`; salud y preparación fuera del prefijo (`/salud`, `/listo`).
- Recursos en plural y en `kebab-case`: `/pedidos`, `/lineas-pedido`.
- Sin verbos en la ruta: `POST /pedidos`, no `/crearPedido`.
- Parámetros de ruta en `snake_case` entre llaves: `/pedidos/{pedido_id}`.
- Parámetros de consulta en `snake_case`: `?limite=20&desplazamiento=0&estado=abierto`.
- Campos JSON en `snake_case`: `pedido_id`, `fecha_creacion`, `total_centimos`.
- Fechas en ISO 8601 con zona UTC: `2026-12-03T21:00:00Z`.
- Importes en céntimos con sufijo: `total_centimos`; nunca `float` para dinero.
- Códigos de error con punto: `pedido.no_encontrado`, `pedido.conflicto`, `auth.no_autorizado`.
- Los códigos HTTP se usan por su significado, no como texto: `404`, `409`, `422`.

## Glosario

| Término | Definición |
|---|---|
| `recurso` | Entidad expuesta en una ruta: pedidos, tareas, usuarios |
| `caso_uso` | Operación de aplicación que orquesta una acción |
| `puerto` | Interfaz que el dominio o la aplicación esperan de infraestructura |
| `repositorio` | Implementación de un puerto de persistencia |
| `contrato` | Esquema Pydantic de entrada o salida de la API |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de API usan el nombre del recurso y el verbo: `prueba_crea_pedido_devuelve_201`.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `crear_pedido` | `createPedido` | Idioma y formato |
| `PedidoCrear` | `PedidoDTO` | Sufijo técnico |
| `pedido_id` | `pedidoID` | Formato de campo |
| `/api/v1/pedidos` | `/api/v1/getPedidos` | Verbo en la ruta |
| `pedido.no_encontrado` | `NOT_FOUND` | Contexto y formato |
| `RepositorioPedidos` | `PedidoRepoImpl` | Sufijo y abreviatura |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Módulos y carpetas en `snake_case`; rutas en plural y sin verbos.
- [ ] Campos JSON en `snake_case`; fechas ISO 8601 y dinero en céntimos.
- [ ] Contratos con sufijo `Crear`, `Actualizar` o `Respuesta`.
- [ ] Cada término de dominio nuevo está en el glosario.

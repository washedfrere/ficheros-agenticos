# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; en MCP, además, el nombre de la tool y su esquema son el contrato que ve el modelo.

## Idioma

- Identificadores, módulos, tools, recursos, prompts y documentación: **español**.
- Nombres de MCP, FastMCP, JSON Schema y la biblioteca estándar conservan su forma original: `FastMCP`, `tool`, `resource`, `prompt`, `stdio`, `streamable-http`.
- Prohibido mezclar idiomas en un mismo identificador: `get_pedido`, `pedido_tool` y `createPedido` son incorrectos.
- Sin tildes ni `ñ` en identificadores, tools ni URIs: `anio`, `numero`, `senal`, `diseno`. En las descripciones, ortografía completa.

## Ficheros y carpetas

- `snake_case`, minúsculas, sin espacios: `pedidos.py`, `crear_pedido.py`.
- Una superficie por módulo: `herramientas/pedidos.py`, `recursos/informes.py`, `prompts/consulta.py`.
- Un caso de uso por acción: `aplicacion/casos_uso/crear_pedido.py`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `servidor.py` | `FastMCP` y registro de la superficie |
| `herramientas/<dominio>.py` | Tools de un dominio |
| `recursos/<nombre>.py` | Resources y plantillas de URI |
| `prompts/<nombre>.py` | Prompts parametrizados |
| `aplicacion/casos_uso/<accion>.py` | Un caso de uso |
| `infraestructura/<sistema>.py` | Cliente de un sistema |
| `dominio/puertos.py` | Protocolos que implementa infraestructura |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |
| `prueba_contrato.py` | Contrato de la superficie MCP |

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `snake_case`, sustantivo | `total_pedidos` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_RESULTADOS` |
| Función | `snake_case`, verbo | `crear_pedido` |
| Tool | `snake_case`, verbo | `crear_pedido`, `listar_pedidos` |
| Recurso | URI con esquema | `mi-mcp://pedidos/{pedido_id}` |
| Prompt | `snake_case`, sustantivo | `resumen_pedido` |
| Booleano | `es_` / `hay_` / `tiene_` / `puede_` | `es_valido`, `hay_error` |
| Clase de dominio | `PascalCase` | `Pedido` |
| Modelo de entrada | `PascalCase` + `Entrada` | `PedidoEntrada` |
| Modelo de salida | `PascalCase` + `Salida` | `PedidoSalida` |
| Servidor | `kebab-case` | `mi-servidor` |
| Variable de entorno | `MCP_` + `UPPER_SNAKE` | `MCP_TRANSPORTE` |
| Código de error | `recurso.motivo` | `pedido.no_encontrado` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `uri`, `api`, `json`, `http`, `tls`, `mcp`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res` están prohibidas.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_valido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `listar_pedidos`, no `hacer_select`.
- Singular para un elemento, plural para una colección: `pedido` / `pedidos`; `linea` / `lineas`.
- La unidad va en el nombre cuando no es obvia: `tiempo_ms`, `tamano_bytes`, `precio_centimos`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_pedidos`, `obj_pedido`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases, solo la primera letra del acrónimo: `ClienteHttp`, `UrlBase`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.

## Tools, recursos y prompts

- El nombre de una tool es un verbo en infinitivo: `crear_pedido`, `listar_pedidos`, `cancelar_pedido`.
- El nombre es único en el servidor y no cambia sin versión mayor del servidor.
- La descripción (docstring) empieza por el verbo y dice qué devuelve y qué efectos tiene.
- Los parámetros son sustantivos claros; los opcionales tienen valor por defecto documentado.
- El retorno es un objeto serializable con nombres estables, no una tupla posicional.
- Las tools de lectura se marcan como read-only; las de escritura, como destructivas si aplica.
- El esquema de una URI es estable: `mi-mcp://<recurso>/<id>`; los parámetros se validan.
- Un recurso no lleva tokens ni datos personales en la URI.
- Un prompt recibe parámetros con nombre y no ejecuta tools.

## Glosario

| Término | Definición |
|---|---|
| `tool` | Acción que el modelo puede invocar |
| `resource` | Dato de solo lectura expuesto por URI |
| `prompt` | Plantilla parametrizada que el cliente puede pedir |
| `transporte` | Canal de comunicación: stdio o Streamable HTTP |
| `superficie` | Conjunto de tools, resources y prompts del servidor |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/`.
- El contrato de la superficie vive en `pruebas/contrato/prueba_contrato.py`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de tools usan el nombre público, no la función interna.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `crear_pedido` | `createPedido` | Idioma |
| `mi-mcp://pedidos/{pedido_id}` | `pedidos/1?token=...` | URI y secreto |
| `PedidoEntrada` | `PedidoDTO` | Sufijo técnico |
| `MCP_TRANSPORTE` | `TRANSPORT` | Prefijo e idioma |
| `resumen_pedido` | `prompt1` | Nombre sin intención |
| `pedido.no_encontrado` | `NOT_FOUND` | Contexto y formato |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Tools con verbo; recursos con URI estable; prompts con nombre.
- [ ] Los parámetros y el retorno están tipados y documentados.
- [ ] Los nombres públicos no cambian sin versión mayor.
- [ ] Cada término de dominio nuevo está en el glosario.

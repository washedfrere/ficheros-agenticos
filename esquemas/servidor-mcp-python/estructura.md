# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Un servidor MCP tiene cuatro piezas separadas: el **servidor** que registra la superficie, las **herramientas/recursos/prompts** que la exponen, la **aplicación** que orquesta casos de uso y el **dominio** que decide. `servidor.py` compone; `__main__.py` arranca el transporte; el dominio no conoce el SDK.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ pyproject.toml
├─ uv.lock
├─ .env.example                    # nombres y valores inocuos, sin secretos
├─ src/
│  └─ <paquete>/
│     ├─ __init__.py
│     ├─ __main__.py               # arranque: stdio o HTTP
│     ├─ servidor.py               # FastMCP y registro de la superficie
│     ├─ configuracion.py          # entorno y transporte validados
│     ├─ herramientas/             # tools
│     │  └─ <dominio>.py
│     ├─ recursos/                 # resources y plantillas de URI
│     │  └─ <nombre>.py
│     ├─ prompts/                  # prompts parametrizados
│     │  └─ <nombre>.py
│     ├─ aplicacion/
│     │  └─ casos_uso/
│     ├─ dominio/
│     │  ├─ modelos.py             # dataclasses y tipos
│     │  ├─ reglas.py              # reglas puras
│     │  └─ puertos.py             # Protocolos que implementa infraestructura
│     ├─ infraestructura/          # APIs, ficheros, bases de datos
│     └─ comun/                    # utilidades puras sin dominio
├─ pruebas/
│  ├─ unidad/
│  ├─ contrato/                    # list_tools, esquemas y errores MCP
│  ├─ integracion/
│  └─ apoyo/
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  └─ adr/                         # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/     # copia de referencia; no se aplica
```

### Variante solo stdio

Si el servidor solo se usa en local, se elimina la configuración de HTTP y el transporte queda fijo en `stdio`. La superficie, los casos de uso y las pruebas no cambian.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/paquete/herramientas/x.py` = 3) |
| Profundidad en `pruebas/` | 4 niveles |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `servidor.py` | 250 líneas; registro, no lógica |
| `__main__.py` | 120 líneas; configuración, transporte y salida |
| Tool individual | 40 líneas; si crece, se extrae un caso de uso |
| Módulo de herramientas | 250 líneas; un dominio por módulo |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/<paquete>/servidor.py` | `FastMCP`, registro de tools, resources y prompts | Reglas de negocio |
| `src/<paquete>/herramientas/` | Funciones `@mcp.tool()` tipadas | SQL, HTTP, reglas |
| `src/<paquete>/recursos/` | `@mcp.resource()` y plantillas de URI | Datos personales en la URI |
| `src/<paquete>/prompts/` | `@mcp.prompt()` parametrizados | Efectos secundarios |
| `src/<paquete>/aplicacion/` | Casos de uso y puertos | SDK de MCP |
| `src/<paquete>/dominio/` | Modelos, reglas y puertos; Python puro | SDK, red, ficheros |
| `src/<paquete>/infraestructura/` | Clientes de APIs, bases de datos, ficheros | Tools |
| `pruebas/unidad/` | Dominio, casos de uso y tools con dobles | Protocolo real |
| `pruebas/contrato/` | `list_tools`, esquemas, errores y recursos | Lógica duplicada |
| `pruebas/apoyo/` | Constructores, servidor de pruebas | Código de producción |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |

## Dirección de dependencias

- `comun/` no importa de ninguna otra carpeta del proyecto.
- `dominio/` importa de `comun/` y de la biblioteca estándar; nunca de `herramientas/`, `aplicacion/` ni `servidor.py`.
- `aplicacion/` importa de `dominio/` (incluidos sus puertos); no conoce el SDK de MCP.
- `infraestructura/` implementa los puertos; no importa `herramientas/`.
- `herramientas/`, `recursos/` y `prompts/` importan de `aplicacion/`, `dominio/` y `comun/`; no implementan reglas.
- `servidor.py` importa los módulos de superficie y los registra.
- `__main__.py` compone configuración, servidor y transporte.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de MCP

- **`stdout` es el protocolo** en stdio: ningún `print`, log ni advertencia puede escribirse ahí. Los logs van a `stderr`.
- **Esquema tipado:** los parámetros y el retorno de una tool se anotan; el SDK genera el JSON Schema. Sin `Any`.
- **Descripciones útiles:** el docstring de la tool es la descripción que ve el modelo; dice qué hace, qué devuelve y qué efectos tiene.
- **Anotaciones:** una tool que solo lee se marca como lectura; una que escribe o borra se marca como destructiva y no idempotente si aplica.
- **Tools finas:** validan, llaman al caso de uso y devuelven un resultado serializable; no contienen SQL ni HTTP.
- **Recursos:** URI estables, MIME type correcto y contenido sin secretos; una plantilla de URI valida sus parámetros.
- **Prompts:** parametrizados y sin efectos; no leen secretos ni ejecutan tools.
- **Transporte:** stdio para local; Streamable HTTP para remoto, con TLS, autenticación y límites.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por un módulo de superficie con nombre de dominio o por `comun/` con un módulo por responsabilidad.

`comun/` es la única excepción y tiene límites: solo funciones puras, cada módulo nombrado por lo que hace y como máximo cinco ficheros. Si crece, se convierte en dominio.

## Ejemplo

Correcto:

```text
src/mi_mcp/
├─ servidor.py
├─ herramientas/pedidos.py
├─ recursos/informes.py
├─ prompts/consulta.py
├─ aplicacion/casos_uso/crear_pedido.py
└─ dominio/reglas.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/mi_mcp/herramientas/pedidos.py` con `select` | La tool no ejecuta SQL |
| `src/mi_mcp/dominio/servidor.py` importando `FastMCP` | El dominio no conoce el SDK |
| `src/mi_mcp/recursos/informes.py` con el token en la URI | La URI no lleva secretos |
| `src/mi_mcp/prompts/consulta.py` llamando a una tool | El prompt no tiene efectos |
| `src/mi_mcp/servidor.py` con la lógica de creación | El servidor solo registra |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] `servidor.py` no supera 250 líneas y no contiene reglas.
- [ ] Las tools no ejecutan SQL ni HTTP; el dominio no conoce el SDK.
- [ ] `stdout` no se usa para logs.

# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Una API HTTP tiene cuatro piezas separadas: la **entrada HTTP** que valida y responde, la **aplicación** que orquesta casos de uso, el **dominio** que decide y la **infraestructura** que persiste y habla con servicios. FastAPI vive en `api/` y `main.py`; SQLAlchemy, en `infraestructura/`; el dominio no conoce ni uno ni otro.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ pyproject.toml
├─ uv.lock
├─ .env.example                    # nombres y valores inocuos, sin secretos
├─ Dockerfile
├─ compose.yaml                    # PostgreSQL local de desarrollo
├─ src/
│  └─ <paquete>/
│     ├─ main.py                   # fábrica de la app, routers y manejadores
│     ├─ configuracion.py          # settings y validación del entorno
│     ├─ api/
│     │  ├─ dependencias.py        # sesión, usuario, paginación
│     │  ├─ errores.py             # problem+json y traducción de excepciones
│     │  ├─ esquemas.py            # contratos Pydantic de entrada y salida
│     │  └─ rutas/
│     │     ├─ salud.py            # /salud y /listo
│     │     └─ <recurso>.py        # un router por recurso
│     ├─ aplicacion/
│     │  └─ casos_uso/             # orquestación; sin FastAPI ni SQLAlchemy
│     ├─ dominio/
│     │  ├─ modelos.py             # dataclasses y tipos
│     │  ├─ reglas.py              # reglas puras
│     │  └─ puertos.py             # Protocolos que implementa infraestructura
│     ├─ infraestructura/
│     │  ├─ base_datos.py          # engine, sesión y unidad de trabajo
│     │  └─ repositorios/          # SQLAlchemy; implementa los puertos
│     └─ comun/                    # utilidades puras sin dominio
├─ migraciones/
│  ├─ env.py
│  └─ versions/                    # una migración por cambio de esquema
├─ pruebas/
│  ├─ unidad/
│  ├─ integracion/
│  └─ apoyo/
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  └─ adr/                         # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/     # copia de referencia; no se aplica
```

### Variante sin base de datos

Si el servicio no persiste, se eliminan `infraestructura/base_datos.py`, `migraciones/` y la dependencia de sesión; los casos de uso reciben un puerto en memoria o un cliente externo. El resto del árbol se mantiene.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/paquete/api/rutas/x.py` = 4) |
| Profundidad en `pruebas/` | 5 niveles, para replicar la estructura |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `main.py` | 120 líneas; fábrica, routers y manejadores |
| `api/rutas/<recurso>.py` | 250 líneas; si crece, se parte por caso de uso |
| `api/esquemas.py` | 250 líneas; si crece, un módulo por recurso |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/<paquete>/main.py` | Fábrica de la app, routers, middleware y manejadores | Lógica de negocio |
| `src/<paquete>/api/` | Rutas, contratos Pydantic, dependencias y errores HTTP | SQLAlchemy, reglas de dominio |
| `src/<paquete>/aplicacion/` | Casos de uso y puertos de aplicación | FastAPI, SQLAlchemy |
| `src/<paquete>/dominio/` | Modelos, reglas y puertos; Python puro | HTTP, base de datos |
| `src/<paquete>/infraestructura/` | Engine, sesión y repositorios SQLAlchemy | FastAPI, DTOs HTTP |
| `src/<paquete>/comun/` | Funciones puras: fechas, paginación, validación genérica | Reglas de negocio |
| `migraciones/` | Alembic y versiones del esquema | Datos de prueba |
| `pruebas/unidad/` | Dominio y casos de uso con dobles | Base de datos real |
| `pruebas/integracion/` | API con `TestClient`, PostgreSQL y migraciones | Lógica duplicada |
| `pruebas/apoyo/` | Constructores, fixtures y contenedores | Código de producción |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |

## Dirección de dependencias

- `comun/` no importa de ninguna otra carpeta del proyecto.
- `dominio/` importa de `comun/` y de la biblioteca estándar; nunca de `api/`, `aplicacion/` ni `infraestructura/`.
- `aplicacion/` importa de `dominio/` (incluidos sus puertos); no conoce FastAPI ni SQLAlchemy.
- `infraestructura/` implementa los puertos con SQLAlchemy; no importa `api/`.
- `api/` importa de `aplicacion/`, `dominio/` y sus contratos; no ejecuta SQL.
- `main.py` compone configuración, infraestructura, casos de uso y routers.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Contrato HTTP

- Prefijo versionado: `/api/v1`. Los endpoints de salud (`/salud`) y preparación (`/listo`) quedan fuera del prefijo.
- JSON con claves en `snake_case`; fechas en ISO 8601 con zona UTC.
- Códigos: `200` lectura, `201` creación, `204` borrado, `400` petición inválida, `401` sin autenticar, `403` sin permiso, `404` no encontrado, `409` conflicto, `422` validación, `429` límite, `500` error interno.
- Errores con `application/problem+json`: `tipo`, `titulo`, `estado`, `codigo`, `detalle` y `instancia`.
- Paginación por `limite` y `desplazamiento`, con `limite` máximo 100 y respuesta que incluye `total`.
- Filtros y ordenación explícitos; sin parámetros adivinados.
- OpenAPI en `/openapi.json` y documentación en `/docs`; los contratos se revisan, no se generan a mano.

## Reglas específicas de API

- `main.py` no contiene lógica: crea la app, registra routers, middleware y manejadores.
- Las rutas no acceden a la base de datos: reciben el repositorio o el caso de uso y traducen el resultado.
- La sesión se crea en la dependencia, se pasa al repositorio y se cierra al terminar; la unidad de trabajo hace `commit` o `rollback`. La ruta no hace `commit`.
- El dominio no conoce `HTTPException`, `Request`, `Response`, `Session` ni `select`.
- Los contratos Pydantic viven en `api/esquemas.py`; los modelos SQLAlchemy, en `infraestructura/repositorios/`.
- El caso de uso recibe el repositorio, no la sesión; el repositorio se construye en `api/dependencias.py`.
- Cada migración de Alembic se revisa y se prueba sobre una base vacía; no se acepta `autogenerate` sin leer el diff.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por una carpeta con nombre de dominio (`dominio/pedidos/`) o por un módulo con nombre de acción (`formatear_fecha.py`).

`comun/` es la única excepción y tiene límites: solo funciones puras, cada módulo nombrado por lo que hace y como máximo cinco ficheros. Si crece, se convierte en dominio.

## Ejemplo

Correcto:

```text
src/mi_api/
├─ main.py
├─ api/
│  ├─ rutas/pedidos.py
│  ├─ esquemas.py
│  └─ errores.py
├─ aplicacion/casos_uso/crear_pedido.py
├─ dominio/pedidos/reglas.py
└─ infraestructura/repositorios/pedidos_sqlalchemy.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/mi_api/dominio/pedidos.py` importando `Session` | SQLAlchemy dentro del dominio |
| `src/mi_api/api/rutas/pedidos.py` con `select(...)` | La ruta no ejecuta SQL |
| `src/mi_api/main.py` con la lógica de creación | `main.py` no contiene negocio |
| `migraciones/versions/` con dos migraciones para el mismo cambio | Una migración por cambio |
| `src/mi_api/api/esquemas.py` con 400 líneas | Los contratos se parten por recurso |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] `main.py` no supera 120 líneas y no contiene reglas de negocio.
- [ ] Las rutas no ejecutan SQL y el dominio no conoce FastAPI ni SQLAlchemy.
- [ ] Cada cambio de esquema tiene su migración de Alembic.

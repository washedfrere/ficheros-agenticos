# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, registro, FastAPI, Pydantic, SQLAlchemy, migraciones y despliegue. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.13.
- Framework: FastAPI + Uvicorn.
- Contratos: Pydantic v2.
- Persistencia: PostgreSQL · SQLAlchemy 2 (síncrono) · Alembic.
- Empaquetado: `uv` + `hatchling`.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest + httpx.
- Interfaz: ninguna; la copia visual es de referencia y no se aplica.

Si el proyecto usa otro framework o una base de datos distinta, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

## Formato

Ruff es la autoridad y no se discute en revisión.

| Opción | Valor |
|---|---|
| Ancho de línea | 100 |
| Indentación | 4 espacios |
| Comillas | Dobles |
| Fin de línea | `LF` |
| Newline final | Sí |
| Target | `py313` |
| Reglas | `E`, `F`, `I`, `UP`, `B`, `SIM`, `ARG`, `C4`, `PTH`, `RUF`, `C901` |

El formateador se ejecuta antes de cada commit. Un cambio que solo reformatea se separa del cambio funcional. `mypy` se ejecuta sobre `src/` en modo estricto.

## Imports

Cuatro grupos, separados por una línea en blanco y ordenados por Ruff (isort):

1. Biblioteca estándar.
2. Dependencias externas.
3. Módulos del proyecto (`api`, `aplicacion`, `dominio`, `infraestructura`, `comun`).
4. Relativos del propio paquete.

```python
from typing import Annotated

from fastapi import APIRouter, Depends, status

from api.dependencias import repositorio_pedidos
from api.esquemas import PedidoCrear, PedidoRespuesta
from aplicacion.casos_uso.crear_pedido import crear_pedido
from dominio.puertos import RepositorioPedidos
```

- Imports absolutos desde `src/`; relativos solo dentro del mismo paquete y a un nivel.
- Sin comodines (`from x import *`).
- Sin imports dentro de funciones salvo carga diferida justificada, con comentario.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores HTTP

- El dominio lanza `ErrorDeDominio` con un código estable; no conoce HTTP.
- Un manejador global traduce `ErrorDeDominio` a `application/problem+json` con el estado correspondiente.
- `HTTPException` solo se usa en la capa `api/`, nunca en dominio ni aplicación.
- `RequestValidationError` se traduce a `422` con el mismo formato de problema, sin filtrar la traza.
- Los errores inesperados devuelven `500` con un mensaje genérico y un identificador de correlación; la traza queda en el registro.
- No se devuelven mensajes de base de datos, nombres de tablas ni rutas internas.

```python
class ErrorDeDominio(Exception):
    """Error de negocio con código estable."""

    def __init__(self, codigo: str, mensaje: str) -> None:
        super().__init__(mensaje)
        self.codigo = codigo
```

## Registro

- Prohibido `print`; se usa `logging` con formato JSON en una línea.
- Cada petición tiene un `request_id` (cabecera `X-Request-ID` o generado); se incluye en logs y en la respuesta de error.
- Se registran método, ruta, estado y duración; nunca el cuerpo completo, cabeceras de autorización ni datos personales.
- Niveles: `DEBUG` en desarrollo, `INFO` para acceso, `WARNING` para lo recuperable, `ERROR` para lo que requiere atención.
- Se registran eventos, no frases: `registro.info("pedido.creado", pedido_id=pedido.id)`.
- No se usa el logger de Uvicorn para datos de negocio; el registro de la aplicación es propio.

## FastAPI

- Fábrica `crear_app()` en `main.py`; el objeto `app` se crea al importar para Uvicorn.
- Un `APIRouter` por recurso, con `prefix` y `tags`; el prefijo global es `/api/v1`.
- Rutas síncronas (`def`) con SQLAlchemy síncrono. Si se necesita `async def`, la base de datos también es asíncrona; no se mezclan.
- Dependencias con `Annotated[T, Depends(...)]`; la sesión se inyecta y se cierra al terminar.
- El caso de uso recibe el repositorio, no la sesión; la sesión solo vive en la dependencia que construye el repositorio.
- `response_model` obligatorio en las rutas que devuelven datos; `status_code` explícito en creación y borrado.
- `extra="forbid"` en los contratos de entrada; los campos desconocidos se rechazan.
- `lifespan` para crear y cerrar el engine; sin estado global mutable.
- CORS con orígenes explícitos; `allow_credentials=True` nunca con `allow_origins=["*"]`.
- Salud (`/salud`) y preparación (`/listo`) separadas: la primera no toca la base de datos; la segunda comprueba dependencias.
- OpenAPI se revisa en cada cambio de contrato; no se oculta una ruta rota con `include_in_schema=False`.

## Pydantic y SQLAlchemy

- Pydantic v2; contratos separados de los modelos de dominio y de las tablas.
- Los contratos de entrada no llevan `id`, `fecha_creacion` ni campos calculados.
- Los contratos de salida se construyen desde el dominio, no desde la tabla.
- SQLAlchemy 2 con `Mapped` y `mapped_column`; sin `declarative_base` antiguo.
- Repositorios con `Session` inyectada; sin `commit` en la ruta.
- Sin consultas en el dominio; sin `select` en `api/`.
- Sin `lazy="joined"` indiscriminado; se usa `selectinload` cuando se conoce el acceso.
- Las migraciones se generan con Alembic y se revisan; una migración por cambio de esquema.
- Los tests de integración usan PostgreSQL, no SQLite, para no ocultar diferencias.

## Interfaz

No aplica. El esquema no genera UI; no se usan tokens, CSS ni componentes. La copia de `sistema-visual-normalizado/` es solo una referencia de marca para documentación o una futura interfaz.

## Ejemplo

Incorrecto:

```python
@app.get("/pedidos")
def listar(sesion: Session = Depends(obtener_sesion)):
    filas = sesion.execute(select(PedidoTabla)).scalars().all()
    return [{"id": fila.id, "total": fila.total} for fila in filas]
```

Correcto:

```python
@router.get("/pedidos", response_model=list[PedidoRespuesta])
def listar_pedidos(
    repositorio: Annotated[RepositorioPedidos, Depends(repositorio_pedidos)],
    limite: int = 20,
) -> list[PedidoRespuesta]:
    """Devuelve los pedidos más recientes."""
    pedidos = listar_recientes(repositorio, limite=limite)
    return [PedidoRespuesta.desde_dominio(pedido) for pedido in pedidos]
```

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `print` ni `except` desnudos.
- [ ] Los errores usan problem+json y no filtran detalles internos.
- [ ] Las rutas no ejecutan SQL; el dominio no conoce FastAPI.
- [ ] `response_model` y `status_code` están declarados.
- [ ] Las migraciones se revisan y los tests usan PostgreSQL.

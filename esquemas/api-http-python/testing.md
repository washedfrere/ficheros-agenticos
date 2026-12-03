# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En una API se verifica el dominio, los casos de uso, las rutas, los errores y la persistencia por separado, y se contrata el JSON que se publica.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Dominio y casos de uso con dobles |
| Integración | Una minoría | `pruebas/integracion/` | Rutas, contratos, PostgreSQL y migraciones |
| Humo | Opcional | Entorno real | Despliegue y una petición de salud |

La suite obligatoria es unidad + integración. El humo se ejecuta antes de desplegar.

## Qué se prueba

- Las reglas de dominio y sus bordes: cero, negativo, vacío, límite, `None`, duplicado.
- Los casos de uso: puertos invocados, transacción, errores y resultados.
- Las rutas: estado, `response_model`, paginación, filtros y cabeceras.
- Los errores: `400`, `401`, `403`, `404`, `409`, `422`, `429` y `500` con problem+json.
- La autenticación y la autorización, incluida la pertenencia a la organización.
- Los contratos: campos obligatorios, campos desconocidos rechazados, fechas y dinero.
- La persistencia: repositorios con PostgreSQL, consultas y migraciones.
- El esquema OpenAPI: rutas, códigos y modelos publicados.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- Los internals de FastAPI, SQLAlchemy o PostgreSQL.
- El texto exacto de un mensaje de error; se comprueba el código y el estado.
- La implementación de una dependencia de terceros.
- Detalles privados: se prueba la API pública, no la función auxiliar.
- La interfaz de usuario: este esquema no tiene.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/<paquete>/dominio/` | 90 % | 85 % |
| `src/<paquete>/aplicacion/` | 90 % | 85 % |
| `src/<paquete>/api/` | 85 % | 80 % |
| `src/` completo | 85 % | 80 % |

Se excluyen `__init__.py`, configuración, `main.py`, migraciones y código generado. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin red real, sin reloj real y sin aleatoriedad sin semilla.
- Aislada: cada prueba crea su estado; ninguna depende del orden de ejecución.
- Limpieza después de cada prueba: transacción revertida, contenedor detenido, mocks y variables de entorno.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Nombres de API con recurso y verbo: `prueba_crea_pedido_devuelve_201`.
- Configuración de pytest:

```toml
[tool.pytest.ini_options]
python_files = ["prueba_*.py"]
python_functions = ["prueba_*"]
testpaths = ["pruebas"]
markers = ["integracion: requiere PostgreSQL"]
```

## Ejemplo

```python
from fastapi.testclient import TestClient

from main import app


def prueba_crea_pedido_devuelve_201() -> None:
    with TestClient(app) as cliente:
        respuesta = cliente.post(
            "/api/v1/pedidos",
            json={"cliente_id": "cliente-1", "lineas": [{"producto_id": "p-1", "cantidad": 1}]},
        )

        assert respuesta.status_code == 201
        assert respuesta.json()["pedido_id"]
```

## Integración con PostgreSQL

- Se usa un contenedor efímero (`testcontainers`) con la misma versión que producción.
- Antes de la suite se ejecutan las migraciones de Alembic; no se crea el esquema a mano.
- Cada prueba corre en una transacción que se revierte al terminar.
- No se usa SQLite: oculta diferencias de tipos, constraints y concurrencia.
- Los repositorios se prueban contra la base real; los casos de uso, con dobles.
- Las pruebas de API pueden sustituir el repositorio por un doble para aislar la ruta; las de integración usan el real.

## Contratos y errores

- Se comprueba el estado, el `Content-Type` `application/problem+json` y las claves `tipo`, `titulo`, `estado`, `codigo` y `detalle`.
- Se comprueba que un campo desconocido devuelve `422` y no se ignora.
- Se comprueba que un listado sin token devuelve `401` y con otro usuario, `403` o `404` según la política.
- Se comprueba que el listado no devuelve datos de otra organización.
- Se comprueba que la paginación respeta `limite` máximo y devuelve `total`.
- OpenAPI se valida en CI; un contrato roto rompe la build.

## Comandos

```bash
uv run pytest
uv run pytest -m "not integracion"
uv run pytest --cov
uv run alembic upgrade head
uv build
```

La CI ejecuta pruebas, cobertura, migraciones y `uv build`; un fallo bloquea la fusión.

## Protocolo ante un bug

1. Escribir una prueba que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa.
4. Dejar la prueba en el repositorio: es la documentación del fallo.

## Verificación

- [ ] Las reglas de dominio y sus bordes tienen prueba.
- [ ] Los casos de uso y las rutas tienen prueba de resultado, error y código.
- [ ] La autenticación, la autorización y la pertenencia tienen prueba.
- [ ] Los contratos y problem+json tienen prueba.
- [ ] La persistencia y las migraciones se prueban con PostgreSQL.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

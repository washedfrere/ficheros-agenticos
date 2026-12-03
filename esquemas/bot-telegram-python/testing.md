# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En un bot se verifica el dominio, los casos de uso, los handlers y la persistencia por separado, sin llamar a Telegram real.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Dominio, casos de uso y handlers con dobles |
| Integración | Una minoría | `pruebas/integracion/` | SQLite temporal, migraciones, idempotencia y flujos |
| Humo | Opcional | Entorno de pruebas | Un bot real con un token de pruebas y un chat privado |

La suite obligatoria es unidad + integración. El humo se ejecuta antes de desplegar.

## Qué se prueba

- Las reglas de dominio y sus bordes: cero, negativo, vacío, límite, `None`, duplicado.
- Los casos de uso: puertos invocados, transacción, errores y resultados.
- Los handlers: que leen el update, llaman al caso de uso y responden por `contexto.bot`.
- La idempotencia: dos updates con el mismo `update_id` producen un solo efecto.
- Las conversaciones: entrada, estados, cancelación y estado final.
- Los comandos: `/start`, `/ayuda`, administración y permisos.
- Los `callback_data`: acción válida, acción desconocida y botón de otro usuario.
- La persistencia: repositorios SQLite, migraciones y consultas parametrizadas.
- Los textos: que el mensaje sale del recurso y escapa el texto del usuario.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- La API de Telegram ni los internals de PTB.
- El texto exacto de un mensaje largo; se comprueba que se envió y con qué recurso.
- El orden de llegada de updates ni la red.
- Detalles privados: se prueba la API pública, no la función auxiliar.
- La interfaz gráfica: este esquema no tiene.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/<paquete>/dominio/` | 90 % | 85 % |
| `src/<paquete>/aplicacion/` | 90 % | 85 % |
| `src/<paquete>/manejadores/` | 80 % | 75 % |
| `src/` completo | 80 % | 75 % |

Se excluyen `__init__.py`, configuración, `bot.py`, `__main__.py`, migraciones y código generado. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin red real, sin reloj real y sin aleatoriedad sin semilla.
- Aislada: cada prueba crea su base SQLite temporal y su `Update`; ninguna depende del orden.
- Limpieza después de cada prueba: fichero temporal, mocks y variables de entorno.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `async def prueba_<comportamiento>(...)` en handlers y casos de uso asíncronos.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Configuración de pytest:

```toml
[tool.pytest.ini_options]
python_files = ["prueba_*.py"]
python_functions = ["prueba_*"]
testpaths = ["pruebas"]
asyncio_mode = "auto"
markers = ["integracion: requiere SQLite temporal"]
```

## Ejemplo

```python
from unittest.mock import AsyncMock

import pytest
from telegram import Update

from manejadores.comandos import manejar_start


@pytest.mark.asyncio
async def prueba_start_responde_con_la_bienvenida(monkeypatch) -> None:
    monkeypatch.setattr("manejadores.comandos.registrar_usuario", AsyncMock())
    update = Update.de_json(
        {
            "update_id": 1,
            "message": {
                "message_id": 1,
                "date": 0,
                "chat": {"id": 10, "type": "private"},
                "from": {"id": 10, "is_bot": False, "first_name": "Ana"},
                "text": "/start",
            },
        },
        AsyncMock(),
    )
    contexto = AsyncMock()

    await manejar_start(update, contexto)

    contexto.bot.send_message.assert_awaited_once()
```

## Integración con SQLite

- Cada prueba usa un fichero temporal en `tmp_path`; no se toca la base de desarrollo.
- Antes de la suite se aplican las migraciones con `PRAGMA user_version`; no se crea el esquema a mano.
- Se comprueban claves foráneas, `WAL`, `busy_timeout` y consultas parametrizadas.
- La idempotencia se prueba insertando el mismo `update_id` dos veces y verificando un solo efecto.
- Las conversaciones se prueban con el `ConversationHandler` y updates simulados; se comprueba el estado final y la cancelación.
- No se usa `pickle` para estado en las pruebas; el estado persistente va a SQLite.

## Handlers y contexto

- Se usa `Update.de_json` con un diccionario realista y un bot simulado.
- El contexto se simula con `AsyncMock`; se comprueba `contexto.bot.send_message`, no la red.
- Los handlers responden por `contexto.bot` para que la prueba no dependa del objeto `Message`.
- Los permisos se prueban con un `user_id` de administrador y otro normal.
- Los `callback_data` se prueban con acción válida, desconocida y de otro usuario.

## Comandos

```bash
uv run pytest
uv run pytest -m "not integracion"
uv run pytest --cov
uv build
```

La CI ejecuta pruebas, cobertura y `uv build`; un fallo bloquea la fusión.

## Protocolo ante un bug

1. Escribir una prueba que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa.
4. Dejar la prueba en el repositorio: es la documentación del fallo.

## Verificación

- [ ] Las reglas de dominio y sus bordes tienen prueba.
- [ ] Los casos de uso y los handlers tienen prueba de resultado y error.
- [ ] La idempotencia y las conversaciones tienen prueba.
- [ ] Los permisos y los `callback_data` tienen prueba.
- [ ] La persistencia y las migraciones se prueban con SQLite temporal.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

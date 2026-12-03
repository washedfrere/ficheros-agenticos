# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En una tarea programada se verifica el dominio, la orquestación, el bloqueo, los reintentos y la persistencia; no se espera al cron real.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Dominio, orquestación y errores con dobles |
| Integración | Una minoría | `pruebas/integracion/` | SQLite temporal, migraciones, bloqueo e idempotencia |
| Humo | Opcional | Entorno de staging | Una ejecución real del workflow con datos de prueba |

La suite obligatoria es unidad + integración. El humo se ejecuta antes de cambiar la programación o el destino.

## Qué se prueba

- Las reglas de dominio y sus bordes: cero, negativo, vacío, límite, `None`, duplicado.
- La clave de ejecución: día, mes, lote y cambio de año en UTC.
- La idempotencia: una clave hecha no repite efectos.
- El bloqueo: dos ejecuciones simultáneas; la segunda sale con `75`.
- Los reintentos: solo errores temporales, máximo 3, espera inyectada.
- Los códigos de salida: `0`, `1`, `2`, `75`.
- La configuración: falta un secreto, valor inválido, límites.
- Los adaptadores: API, ficheros y alertas con dobles.
- Las guardas de acciones destructivas: lote máximo, permiso y dry-run.
- La persistencia: migraciones, consultas parametrizadas y transacciones.
- El workflow: sintaxis, `schedule`, `concurrency`, `timeout` y permisos.

## Qué no se prueba

- El cron real ni la puntualidad de GitHub Actions.
- `time.sleep` real; se inyecta la espera o se usa un reloj falso.
- La red real ni la API de terceros.
- El contenido exacto de un log; se comprueba el evento y que no haya datos prohibidos.
- Detalles privados: se prueba la API pública, no la función auxiliar.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/<paquete>/dominio/` | 90 % | 85 % |
| `src/<paquete>/tarea.py` | 85 % | 80 % |
| `src/<paquete>/adaptadores/` | 85 % | 80 % |
| `src/` completo | 85 % | 80 % |

Se excluyen `__init__.py`, configuración, `__main__.py`, migraciones y código generado. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin red real, sin reloj real y sin esperas reales.
- Aislada: cada prueba crea su SQLite temporal y su reloj; ninguna depende del orden.
- Limpieza después de cada prueba: fichero temporal, bloqueo liberado y mocks.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Configuración de pytest:

```toml
[tool.pytest.ini_options]
python_files = ["prueba_*.py"]
python_functions = ["prueba_*"]
testpaths = ["pruebas"]
markers = ["integracion: requiere SQLite temporal"]
```

## Ejemplo

```python
from datetime import UTC, datetime

from tarea import Resultado, ejecutar


def prueba_no_repite_una_clave_hecha(repositorio) -> None:
    repositorio.registrar_hecho("2026-12-03")

    resultado = ejecutar("2026-12-03", ahora=datetime(2026, 12, 3, 3, 0, tzinfo=UTC))

    assert resultado is Resultado.ya_hecha
```

## Integración con SQLite

- Cada prueba usa un fichero temporal en `tmp_path`; no se toca la base de producción.
- Antes de la suite se aplican las migraciones con `PRAGMA user_version`; no se crea el esquema a mano.
- Se comprueban claves foráneas, `WAL`, `busy_timeout` y consultas parametrizadas.
- El bloqueo se prueba con dos conexiones: la segunda no adquiere y sale con `75`.
- La idempotencia se prueba insertando la misma clave dos veces y verificando un solo efecto.
- Un fallo a mitad de lote deja el estado en `fallido`, no en `hecho`.

## Tiempo y reintentos

- El reloj se inyecta como `datetime` fijo o como objeto `Reloj`; no se usa la fecha real.
- El cambio de año, el fin de mes y el horario de verano se prueban con fechas concretas en UTC.
- La espera entre reintentos se inyecta (`dormir` falso) para no ralentizar la suite.
- Se comprueba que un `ErrorDeDominio` no se reintenta y que un `ErrorTemporal` sí.
- Se comprueba que el bloqueo se libera incluso cuando el trabajo falla.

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
- [ ] La clave de ejecución se prueba en UTC y en los bordes de calendario.
- [ ] La idempotencia, el bloqueo y los reintentos tienen prueba.
- [ ] Los códigos de salida y la configuración tienen prueba.
- [ ] La persistencia y las migraciones se prueban con SQLite temporal.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

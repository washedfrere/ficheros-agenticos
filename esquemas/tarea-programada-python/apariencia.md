# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, registro, tiempo, reintentos, bloqueo, SQLite y programación. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.13.
- Ejecución: una vez por disparo; GitHub Actions `schedule` o cron/systemd.
- Persistencia: SQLite con `sqlite3` y migraciones SQL.
- Empaquetado: `uv` + `hatchling`.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest.
- Interfaz: ninguna; la copia visual es de referencia y no se aplica.

Si el proyecto cambia de orquestador o de base de datos, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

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
3. Módulos del proyecto (`dominio`, `adaptadores`, `comun`).
4. Relativos del propio paquete.

```python
from datetime import UTC, datetime
from pathlib import Path

from dominio.reglas import calcular_periodo
from adaptadores.estado_sqlite import RepositorioEjecuciones
from adaptadores.alertas import enviar_alerta

from .configuracion import Configuracion
```

- Imports absolutos desde `src/`; relativos solo dentro del mismo paquete y a un nivel.
- Sin comodines (`from x import *`).
- Sin imports dentro de funciones salvo carga diferida justificada, con comentario.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores y códigos de salida

- Se lanza `ErrorDeDominio` con un código estable y un mensaje en español.
- Prohibido `raise Exception`, `raise "error"` o errores sin mensaje.
- `except` específico y `raise ... from error` para conservar la causa.
- Prohibido el `except` desnudo y el `except Exception: pass`.
- `sys.exit` solo se usa en `__main__.py`; la tarea devuelve un resultado o lanza un error.
- `ErrorTemporal` marca lo reintentable; `ErrorDeDominio` es definitivo.
- Códigos: `0` éxito, `1` fallo definitivo, `2` configuración inválida, `75` fallo temporal agotado.

```python
class ErrorDeDominio(Exception):
    """Error de negocio no reintentable."""

    def __init__(self, codigo: str, mensaje: str) -> None:
        super().__init__(mensaje)
        self.codigo = codigo


class ErrorTemporal(ErrorDeDominio):
    """Error recuperable: se puede reintentar con espera."""
```

## Registro

- Prohibido `print`; se usa `logging` con formato JSON en una línea.
- Se registra la clave de ejecución, la fase, el resultado y la duración; nunca datos personales ni el contenido completo de las filas.
- Niveles: `DEBUG` en desarrollo, `INFO` para inicio/fin, `WARNING` para lo recuperable, `ERROR` para lo que requiere atención.
- Se registran eventos, no frases: `registro.info("tarea.inicio", clave="2026-12-03")`.
- En GitHub Actions, el log va a `stdout`; no se enmascaran secretos a mano, se usan los secretos del repositorio.
- La alerta de fallo incluye el código, la clave y el identificador de ejecución, no la traza ni datos personales.

## Tiempo y claves

- El reloj se inyecta: la tarea recibe `ahora: datetime` o un `Reloj` con `ahora()`; no llama a `datetime.now()` repartido por el código.
- Todas las fechas se calculan en UTC; la zona del scheduler se documenta y se convierte una sola vez.
- La clave de ejecución se deriva de la ventana (`AAAA-MM-DD`, `AAAA-MM` o lote) y no de la hora exacta.
- Los cálculos de fin de mes usan `calendar` o `zoneinfo`, no sumas de 30 días.
- Las pruebas fijan el reloj; nunca dependen de la fecha real.

## Reintentos y bloqueo

- Máximo 3 reintentos; espera exponencial (1 s, 2 s, 4 s) con jitter pequeño.
- Solo se reintentan `ErrorTemporal`, timeouts y errores 5xx; nunca validación, `400`, `401` o `404`.
- El bloqueo se adquiere con una transacción `BEGIN IMMEDIATE` y una clave única; si no se obtiene, se sale con `75`.
- El bloqueo se libera en `finally`, incluso si falla el trabajo.
- La ejecución se registra como `en_curso`, `hecho` o `fallido`; una clave `hecho` no se repite.
- Un reintento no vuelve a ejecutar efectos ya confirmados; la idempotencia se comprueba antes.

## SQLite

- `PRAGMA journal_mode=WAL`, `PRAGMA busy_timeout=5000` y `PRAGMA foreign_keys=ON` al abrir.
- Una conexión corta por ejecución; no se comparte entre hilos.
- Consultas parametrizadas; prohibido concatenar SQL con entrada del usuario.
- Transacciones explícitas para el bloqueo y el registro del resultado.
- Migraciones versionadas con `PRAGMA user_version`; una migración por cambio.
- La base vive en `TAREA_RUTA_BASE_DATOS`; en producción, en un volumen con permisos `0600`.

## Programación

- La expresión cron se documenta en UTC y se prueba con la siguiente ejecución esperada.
- GitHub Actions usa `concurrency` para no solapar ejecuciones y `timeout-minutes` para no colgarse.
- El workflow declara `permissions: contents: read` y solo los secretos que necesita.
- `workflow_dispatch` permite una ejecución manual con la misma lógica.
- El proceso no se queda vivo: termina con código de salida y el scheduler decide el siguiente disparo.
- Si el scheduler se retrasa, la clave de ventana evita duplicar el trabajo del día.

## Interfaz

No aplica. El esquema no genera UI; no se usan tokens, CSS ni componentes. La copia de `sistema-visual-normalizado/` es solo una referencia de marca para documentación o una futura web.

## Ejemplo

Incorrecto:

```python
def ejecutar() -> None:
    if Path("estado.txt").exists():
        return
    datos = leer_api()
    escribir(datos)
    Path("estado.txt").write_text("hecho")
```

Correcto:

```python
def ejecutar(clave: str, ahora: datetime) -> Resultado:
    """Ejecuta la tarea una sola vez para la clave dada."""
    if repositorio.esta_hecha(clave):
        return Resultado.ya_hecha
    with repositorio.bloqueo(clave):
        datos = fuente.leer(ahora)
        repositorio.registrar_hecho(clave, datos)
    return Resultado.hecha
```

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `print` ni `except` desnudos.
- [ ] El reloj se inyecta y todas las fechas se calculan en UTC.
- [ ] Los reintentos son acotados y solo para errores temporales.
- [ ] El bloqueo se adquiere y se libera en `finally`.
- [ ] El workflow declara permisos, concurrencia y timeout.
- [ ] SQLite usa WAL, `busy_timeout`, claves foráneas y consultas parametrizadas.

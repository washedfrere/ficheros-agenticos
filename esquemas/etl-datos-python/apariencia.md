# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, registro, pandas, DuckDB, Parquet, idempotencia y orquestación. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.13.
- Transformación: pandas 2.
- Consultas y validación: DuckDB.
- Almacén: Parquet particionado (local o S3).
- Orquestación: cron, GitHub Actions o Airflow/Dagster; externa al proceso.
- Empaquetado: `uv` + `hatchling`.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest.
- Interfaz: ninguna; la copia visual es de referencia y no se aplica.

Si el proyecto cambia de motor o de almacén, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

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

El formateador se ejecuta antes de cada commit. Un cambio que solo reformatea se separa del cambio funcional. `mypy` se ejecuta sobre `src/` en modo estricto; pandas se tipa con `pandas-stubs`.

## Imports

Cuatro grupos, separados por una línea en blanco y ordenados por Ruff (isort):

1. Biblioteca estándar.
2. Dependencias externas.
3. Módulos del proyecto (`dominio`, `extraccion`, `transformacion`, `carga`, `comun`).
4. Relativos del propio paquete.

```python
from datetime import UTC, datetime
from pathlib import Path

import duckdb
import pandas as pd

from dominio.contratos import ContratoPedidos
from transformacion.limpiar_pedidos import limpiar_pedidos

from .configuracion import Configuracion
```

- Imports absolutos desde `src/`; relativos solo dentro del mismo paquete y a un nivel.
- Sin comodines (`from x import *`).
- Sin imports dentro de funciones salvo carga diferida justificada, con comentario.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores

- `ErrorDeContrato` para un esquema que no se cumple; `ErrorDeCalidad` para una comprobación fallida; `ErrorTemporal` para una fuente que se puede reintentar.
- Prohibido `raise Exception`, `raise "error"` o errores sin mensaje.
- `except` específico y `raise ... from error` para conservar la causa.
- Prohibido el `except` desnudo y el `except Exception: pass`.
- Un fallo de contrato detiene la carga; no se escribe una tabla a medias.
- Las filas inválidas se apartan a cuarentena con el motivo, no se descartan en silencio.
- `sys.exit` solo se usa en `__main__.py`; el pipeline devuelve un resultado o lanza un error.

```python
class ErrorDeContrato(Exception):
    """El DataFrame no cumple el contrato esperado."""


class ErrorDeCalidad(Exception):
    """Una comprobación de calidad supera el umbral permitido."""
```

## Registro

- Prohibido `print`; se usa `logging` con formato JSON en una línea.
- Se registra la clave de ejecución, la fase, la tabla, el recuento de filas y la duración; nunca el contenido de las filas ni datos personales.
- Niveles: `DEBUG` en desarrollo, `INFO` para inicio/fin de fase, `WARNING` para cuarentena, `ERROR` para fallo.
- Se registran eventos, no frases: `registro.info("fase.fin", tabla="pedidos", filas=1200)`.
- El log de una ejecución se puede reconstruir desde la tabla de linaje.

## pandas

- Tipos explícitos al leer: `dtype`, `parse_dates`, `dtype_backend` cuando aplique.
- Fechas en UTC con `pd.to_datetime(..., utc=True)`; nunca se comparan fechas naive con conscientes.
- Importes en céntimos enteros; no se usa `float` para dinero.
- Sin `iterrows` para transformar; se usan operaciones vectorizadas o SQL.
- Sin `SettingWithCopyWarning`: se usa `.loc` o `.copy()` de forma explícita.
- Sin `inplace=True` encadenado; se prefiere asignación clara.
- Los nulos se tratan con una política declarada (descartar, imputar, cuarentena), no por accidente.
- Las transformaciones son puras: reciben un DataFrame y devuelven otro; no leen ni escriben.

## DuckDB

- Las consultas complejas viven en `sql/`; no se concatenan cadenas con entrada del usuario.
- Los parámetros se pasan con `?` o `$nombre`; nunca se interpola una ruta o un valor.
- Se lee Parquet con `read_parquet` y se escribe con `COPY ... TO` o `to_parquet`.
- Las consultas se prueban con datos pequeños y se miden con datos reales.
- No se deja una conexión DuckDB global compartida entre hilos.

## Parquet e idempotencia

- Particiones por `anio=AAAA/mes=MM/dia=DD` (o la unidad del proyecto); una ejecución escribe su partición.
- Reejecutar la misma ventana sobrescribe la partición, no duplica filas.
- Escritura atómica: se escribe en un directorio temporal y se renombra al final.
- Compresión `zstd` por defecto; se documenta si se usa otra.
- Columnas de metadatos `_origen`, `_lote`, `_cargado_en` en las tablas.
- Un cambio de esquema se versiona y se migra; no se rompe una tabla existente sin aviso.
- La carga en el almacén usa una transacción o un `MERGE` idempotente.

## Orquestación

- El proceso se ejecuta una vez y termina con código `0`, `1`, `2` o `75`.
- La ventana se pasa por argumento o configuración; no se adivina la fecha del sistema.
- La orquestación externa decide el horario y los reintentos; el pipeline no programa nada.
- Una ejecución concurrente se evita con un bloqueo o una clave de ejecución única.
- El cierre libera conexiones y temporales en `finally`.

## Interfaz

No aplica. El esquema no genera UI; no se usan tokens, CSS ni componentes. La copia de `sistema-visual-normalizado/` es solo una referencia de marca para documentación o un futuro panel.

## Ejemplo

Incorrecto:

```python
def procesar(ruta: str) -> None:
    datos = pd.read_csv(ruta)
    for indice, fila in datos.iterrows():
        datos.loc[indice, "total"] = fila["precio"] * fila["cantidad"]
    datos.to_parquet("datos/oro/pedidos.parquet")
    print("ok", len(datos))
```

Correcto:

```python
def procesar(ruta: Path, particion: str) -> int:
    """Lee, transforma y escribe una partición de forma idempotente."""
    pedidos = pd.read_parquet(ruta)
    pedidos = limpiar_pedidos(pedidos)
    escribir_particion(pedidos, "datos/oro/pedidos", particion)
    registro.info("carga.fin", tabla="pedidos", filas=len(pedidos))
    return len(pedidos)
```

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `print` ni `except` desnudos.
- [ ] pandas usa dtypes explícitos, UTC y operaciones vectorizadas.
- [ ] DuckDB usa consultas parametrizadas y SQL versionado.
- [ ] Las particiones son idempotentes y la escritura es atómica.
- [ ] Los metadatos de linaje están presentes y no se registran datos personales.

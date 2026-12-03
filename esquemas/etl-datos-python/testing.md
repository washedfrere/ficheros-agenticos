# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En un pipeline se verifica el contrato, la transformación, la calidad, la idempotencia y el linaje con datos pequeños; no se depende de la fuente real.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Contratos, transformaciones, calidad y claves |
| Integración | Una minoría | `pruebas/integracion/` | DuckDB, Parquet, particiones y linaje |
| Humo | Opcional | Entorno de staging | Una ejecución real con una fuente de pruebas |

La suite obligatoria es unidad + integración. El humo se ejecuta antes de cambiar la ventana o el destino.

## Qué se prueba

- Los contratos: columnas, tipos, nulos, claves y rangos.
- Las transformaciones: nulos, duplicados, fechas, importes y agregaciones.
- La calidad: umbrales, cuarentena y motivo.
- La idempotencia: reejecutar la misma ventana no duplica filas.
- Las particiones: se escribe solo la ventana y no se tocan las demás.
- El linaje: fuente, ventana, recuento y checks quedan registrados.
- La escritura atómica y la recuperación de un fallo a mitad.
- El backfill: un rango de fechas produce las particiones esperadas.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- La API o la base de datos de origen reales.
- El rendimiento con el volumen completo; se mide aparte.
- Los internals de pandas, DuckDB o Parquet.
- El contenido exacto de un log; se comprueba el evento y que no haya datos prohibidos.
- Detalles privados: se prueba la API pública, no la función auxiliar.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/<paquete>/dominio/` | 90 % | 85 % |
| `src/<paquete>/transformacion/` | 90 % | 85 % |
| `src/<paquete>/extraccion/` y `carga/` | 80 % | 75 % |
| `src/` completo | 85 % | 80 % |

Se excluyen `__init__.py`, configuración, `__main__.py` y código generado. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin red real, sin reloj real y sin aleatoriedad sin semilla.
- Aislada: cada prueba usa su directorio temporal y su base DuckDB.
- Limpieza después de cada prueba: ficheros temporales, conexiones y variables de entorno.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Los fixtures se nombran por el caso: `pedidos_con_nulos.csv`, `pedidos_duplicados.parquet`.

## Ejemplo

```python
import pandas as pd
import pytest

from dominio.contratos import ErrorDeContrato, validar_contrato_pedidos
from transformacion.limpiar_pedidos import limpiar_pedidos


def prueba_limpia_nulos_y_normaliza_fechas() -> None:
    pedidos = pd.DataFrame(
        {
            "pedido_id": ["1", "2"],
            "fecha_alta": ["2026-12-03", None],
            "importe_centimos": [1000, 2000],
        }
    )

    limpios = limpiar_pedidos(pedidos)

    assert str(limpios["fecha_alta"].dtype) == "datetime64[ns, UTC]"
    assert limpios["fecha_alta"].isna().sum() == 1


def prueba_contrato_falla_si_falta_una_columna() -> None:
    with pytest.raises(ErrorDeContrato):
        validar_contrato_pedidos(pd.DataFrame({"pedido_id": ["1"]}))
```

## Idempotencia y particiones

- Se ejecuta dos veces la misma ventana y se comprueba que el recuento no cambia.
- Se comprueba que la partición `anio=2026/mes=12/dia=03` existe una sola vez.
- Se comprueba que una ejecución de otra ventana no borra la anterior.
- Se simula un fallo a mitad y se verifica que no queda una partición a medias.
- Se prueba el backfill de un rango y el número de particiones generadas.

## Integración con DuckDB y Parquet

- Cada prueba usa un directorio temporal y una base DuckDB en memoria o temporal.
- Se escribe y se lee Parquet con `pyarrow`; se comprueba el esquema y los tipos.
- Se valida que las consultas de `sql/` se ejecutan y devuelven las columnas esperadas.
- Se comprueba el linaje en la tabla de ejecuciones.
- No se usan datos reales ni rutas absolutas del entorno.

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

- [ ] Los contratos y sus bordes tienen prueba.
- [ ] Las transformaciones y la calidad tienen prueba.
- [ ] La idempotencia, las particiones y el linaje tienen prueba.
- [ ] La escritura atómica y el backfill tienen prueba.
- [ ] DuckDB y Parquet se prueban con datos sintéticos.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En una librería se verifica el comportamiento, el contrato de la API pública y la instalación del wheel; no se prueba la aplicación de quien la usa.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Comportamiento interno y bordes |
| Contrato de API | Una minoría | `pruebas/api/` | Imports, firmas, errores y compatibilidad |
| Integración | Opcional | `pruebas/integracion/` | Extras, servicios externos o sistema de ficheros |
| Instalación | Un humo | CI de publicación | Wheel en un entorno limpio |

La suite obligatoria es unidad + contrato de API. La instalación se prueba antes de publicar.

## Qué se prueba

- El comportamiento público y sus bordes: cero, negativo, vacío, límite, `None`, duplicado.
- La API pública: que los nombres de `__all__` se importan y las firmas son las documentadas.
- Las excepciones: tipo, mensaje y condición.
- Los extras: que sin la dependencia opcional el error explica qué instalar.
- La compatibilidad: matriz de Python del mínimo al máximo.
- Los ejemplos de los docstrings (`doctest`) cuando son ejecutables.
- El wheel: se instala en un entorno limpio y se importa sin efectos.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- La aplicación del consumidor ni su configuración.
- Los internals de la biblioteca estándar o de una dependencia opcional.
- El texto exacto de la documentación generada.
- Detalles privados: se prueba la API pública, no `_interno/` en las pruebas de contrato.
- Red real; se usan dobles o `httpx.MockTransport` si hay HTTP.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/<paquete>/` | 90 % | 85 % |
| `pruebas/api/` | — | Contrato completo de `__all__` |

Se excluyen `__init__.py` de reexportación, configuración, código generado y `py.typed`. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin red real, sin reloj real y sin aleatoriedad sin semilla.
- Aislada: cada prueba crea su estado; ninguna depende del orden.
- Limpieza después de cada prueba: ficheros temporales, variables de entorno y mocks.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/`.
- El contrato de la API vive en `pruebas/api/prueba_api.py`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.

## Ejemplo

```python
import pytest

from mi_libreria import ErrorDeRango, Linea, calcular_total


def prueba_calcula_el_total_en_centimos() -> None:
    assert calcular_total([Linea(precio_centimos=1_000, cantidad=1)]) == 1_000


def prueba_lanza_error_con_cantidad_negativa() -> None:
    with pytest.raises(ErrorDeRango) as error:
        calcular_total([Linea(precio_centimos=1_000, cantidad=-1)])

    assert error.value.codigo == "cantidad.negativa"
```

## Contrato de API

- Se importa cada nombre de `__all__` desde el paquete, no desde `_interno/`.
- Se comprueba que un nombre eliminado deja de existir y que la versión mayor lo refleja.
- Se comprueba que las firmas aceptan los argumentos documentados y rechazan los no documentados.
- Se comprueba que importar el paquete no escribe, no lee ficheros y no configura logging.
- Se comprueba que `py.typed` está en el wheel y que mypy ve los tipos.
- Un cambio incompatible se marca en `CHANGELOG.md` y sube la versión mayor.

## Matriz y empaquetado

```yaml
# CI: una ejecución por versión soportada
strategy:
  matrix:
    python-version: ["3.11", "3.12", "3.13"]
```

- La matriz ejecuta pruebas, `ruff`, `mypy` y `uv build`.
- El mínimo soportado es obligatorio; un fallo ahí bloquea la publicación.
- El wheel se instala en un entorno limpio y se importa; se comprueba que no arrastra ficheros de desarrollo.
- El sdist se construye y se revisa su contenido.
- `pip-audit` se ejecuta sobre el entorno de desarrollo.

## Comandos

```bash
uv run pytest
uv run pytest --cov
uv run ruff check .
uv run ruff format --check .
uv run mypy src
uv build
```

La CI ejecuta la matriz, cobertura y build; un fallo bloquea la fusión y la publicación.

## Protocolo ante un bug

1. Escribir una prueba que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa y la matriz mínima.
4. Dejar la prueba en el repositorio: es la documentación del fallo.

## Verificación

- [ ] El comportamiento público y sus bordes tienen prueba.
- [ ] El contrato de `__all__`, firmas y errores tiene prueba.
- [ ] Los extras y su error de instalación tienen prueba.
- [ ] La matriz de Python se ejecuta en CI y el mínimo pasa.
- [ ] El wheel se instala en un entorno limpio y se importa sin efectos.
- [ ] La cobertura alcanza el umbral sin exclusiones nuevas.

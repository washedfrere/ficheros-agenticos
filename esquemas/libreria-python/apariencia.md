# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, registro, compatibilidad, deprecación y publicación. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.11–3.13 (rango mínimo soportado).
- Producto: librería publicable.
- Backend de build: `hatchling`.
- Gestor de entorno: `uv`.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest en matriz 3.11, 3.12 y 3.13.
- Publicación: `uv build` + `uv publish` a PyPI o a un índice privado.
- Interfaz: ninguna; la copia visual es de referencia y no se aplica.

Si el proyecto cambia de backend o de rango, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

## Formato

Ruff es la autoridad y no se discute en revisión.

| Opción | Valor |
|---|---|
| Ancho de línea | 100 |
| Indentación | 4 espacios |
| Comillas | Dobles |
| Fin de línea | `LF` |
| Newline final | Sí |
| Target | `py311` (el mínimo soportado) |
| Reglas | `E`, `F`, `I`, `UP`, `B`, `SIM`, `ARG`, `C4`, `PTH`, `RUF`, `C901` |

El formateador se ejecuta antes de cada commit. Un cambio que solo reformatea se separa del cambio funcional. `mypy` se ejecuta sobre `src/` en modo estricto.

## Compatibilidad

- `requires-python` declara el rango; el código no usa sintaxis ni APIs más nuevas que el mínimo.
- Para 3.11, `X | Y`, `tomllib` y `typing.Self` están disponibles; no se usan APIs de 3.12 sin un fallback.
- Las APIs nuevas se aíslan en `_interno/compatibilidad.py` con una guarda y una prueba por versión.
- La matriz de CI prueba el mínimo y el máximo; un fallo en el mínimo bloquea la publicación.
- `from __future__ import annotations` se usa solo si el módulo lo necesita; no se añade por costumbre.

## Imports

Cuatro grupos, separados por una línea en blanco y ordenados por Ruff (isort):

1. Biblioteca estándar.
2. Dependencias externas.
3. Módulos públicos del paquete.
4. Módulos internos o relativos.

```python
from collections.abc import Sequence
from dataclasses import dataclass

from mi_libreria.tipos import Linea
from mi_libreria._interno.parseo import parsear
```

- Imports absolutos desde el paquete; relativos solo dentro de `_interno/` y a un nivel.
- `TYPE_CHECKING` para imports que solo se usan en anotaciones.
- Sin comodines (`from x import *`).
- Sin imports dentro de funciones salvo dependencias opcionales o compatibilidad, con comentario.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores

- La librería define una base pública `ErrorDeMiLibreria` y errores específicos que heredan de ella.
- Prohibido `raise Exception`, `raise "error"` o errores sin mensaje.
- `except` específico y `raise ... from error` para conservar la causa.
- Prohibido el `except` desnudo y el `except Exception: pass`.
- Las excepciones públicas documentan cuándo se lanzan y no exponen detalles internos.
- La librería no captura errores para ocultarlos: si no puede resolverlos, los propaga.
- Una deprecación usa `warnings.warn(..., DeprecationWarning, stacklevel=2)` y se elimina en la siguiente versión mayor.

```python
class ErrorDeMiLibreria(Exception):
    """Base de los errores públicos de la librería."""


class ErrorDeRango(ErrorDeMiLibreria):
    """El valor está fuera del rango permitido."""
```

## Registro

- La librería no configura `logging` ni escribe en `stdout`/`stderr`.
- Cada módulo usa `registro = logging.getLogger(__name__)` y añade un `NullHandler` en `__init__.py`.
- No se registran datos personales ni parámetros completos; se registra el evento y el identificador.
- El consumidor decide el nivel y el destino; la librería no impone manejadores.
- Prohibido `print`; un script de `scripts/` puede usar `console.info`, pero no la librería.

## API y empaquetado

- `__all__` enumera la API pública; `py.typed` se incluye en el wheel.
- La versión vive en `pyproject.toml` y se lee con `importlib.metadata.version`.
- Sin `setup.py` ni `setup.cfg`; `hatchling` construye wheel y sdist.
- `uv build` genera ambos artefactos; `uv publish` publica con un token del entorno.
- El wheel se instala en un entorno limpio y se importa sin efectos.
- Los extras se declaran en `[project.optional-dependencies]` y se documentan.
- La documentación de API se genera desde los docstrings; no se escribe a mano.

## Ejemplo

Incorrecto:

```python
import logging

logging.basicConfig(level=logging.INFO)

def calcular_total(lineas):
    print("calculando", len(lineas))
    return sum(linea.precio * linea.cantidad for linea in lineas)
```

Correcto:

```python
import logging

registro = logging.getLogger(__name__)


def calcular_total(lineas: Sequence[Linea]) -> int:
    """Calcula el total en céntimos."""
    registro.debug("calculo.inicio", extra={"lineas": len(lineas)})
    return sum(linea.precio * linea.cantidad for linea in lineas)
```

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `print` ni `except` desnudos.
- [ ] No hay efectos al importar ni configuración de logging.
- [ ] La API pública está en `__all__` y `py.typed` está en el wheel.
- [ ] El código funciona en el mínimo de Python declarado.
- [ ] `uv build` genera wheel y sdist y el wheel instala en un entorno limpio.

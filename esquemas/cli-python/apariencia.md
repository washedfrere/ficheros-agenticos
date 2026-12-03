# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, registro, contrato de terminal, `argparse` y empaquetado. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.13.
- Producto: herramienta de línea de comandos.
- Parser: `argparse` de la biblioteca estándar.
- Empaquetado: `uv` + `hatchling`; punto de entrada `paquete.cli:main`.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest.
- Interfaz: terminal; sin UI gráfica. La copia visual es de referencia y no se aplica.

Si el proyecto usa otro parser o empaquetado, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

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
3. Módulos del proyecto (`dominio`, `comandos`, `adaptadores`, `comun`).
4. Relativos del propio paquete.

```python
from pathlib import Path

import httpx

from dominio.importacion import filtrar_lineas
from dominio.modelos import OpcionesImportacion
from adaptadores.csv import LectorCsv

from .comandos.importar import importar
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
- `sys.exit` solo se usa en `cli.py`; los comandos devuelven un resultado o lanzan un error.
- `argparse` sale con `2` ante un uso incorrecto; no se captura para convertirlo en `1`.
- `KeyboardInterrupt` se traduce a `130` sin traza.
- `BrokenPipeError` se traduce a `0` tras cerrar `stdout`, sin ensuciar `stderr`.

```python
class ErrorDeDominio(Exception):
    """Error de negocio con código estable."""

    def __init__(self, codigo: str, mensaje: str) -> None:
        super().__init__(mensaje)
        self.codigo = codigo
```

## Registro y salida

- **`stdout`:** solo el resultado. En `--json`, un único objeto JSON.
- **`stderr`:** diagnóstico, progreso, avisos y errores.
- Prohibido `print` en dominio, comandos y adaptadores; solo la capa de presentación escribe en `stdout`.
- El registro va a `stderr` con `logging`; nunca a `stdout`.
- Niveles: `DEBUG` con `--detallado`, `INFO` por defecto, `WARNING` para lo recuperable, `ERROR` para lo que requiere atención.
- `--silencio` silencia `INFO` y progreso, no los errores.
- No se registran secretos, tokens ni cuerpos de ficheros completos.
- Sin color si `stdout` no es un TTY o si existe `NO_COLOR`.

## argparse

- Un parser por comando, registrado en `cli.py` con `add_subparsers(dest="comando", required=True)`.
- Los tipos se declaran en el parser: `type=Path` para rutas, `type=int` para números.
- Las opciones largas usan `kebab-case`; las cortas, una letra.
- `--version` y `--help` están siempre disponibles; `--json`, `--silencio` y `--detallado` son globales.
- Los valores por defecto se documentan en la ayuda (`ArgumentDefaultsHelpFormatter`).
- La validación de negocio no vive en `type=`: el parser convierte, el comando valida.
- Los errores de uso los emite `argparse` por `stderr` con código `2`.

## Empaquetado

- `pyproject.toml` con `hatchling`; sin `setup.py` ni `setup.cfg`.
- Punto de entrada en `[project.scripts]`: `mi-cli = "mi_cli.cli:main"`.
- `uv build` genera el wheel y el sdist; la CI lo ejecuta.
- La versión se lee con `importlib.metadata.version` o se declara en `pyproject.toml`; no se duplica en dos sitios.
- `uvx` o `pipx` instalan la herramienta sin ensuciar el entorno del usuario.

## Interfaz

No aplica. El esquema no genera UI gráfica; no se usan tokens, CSS ni componentes. La copia de `sistema-visual-normalizado/` es solo una referencia de marca para documentación o una futura interfaz.

## Ejemplo

Incorrecto:

```python
import sys
from pathlib import Path

def importar(ruta):
    if not Path(ruta).exists():
        print("no existe")
        sys.exit(1)
    for linea in Path(ruta).read_text().splitlines():
        print(linea)
```

Correcto:

```python
from pathlib import Path

from adaptadores.csv import LectorCsv
from dominio.importacion import filtrar_lineas


def importar(ruta: Path) -> list[str]:
    """Importa las líneas no vacías de un fichero CSV."""
    lineas = LectorCsv(ruta).leer()
    return filtrar_lineas(lineas, limite=100)
```

La presentación y el código de salida se deciden en `cli.py`, no en el comando.

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `except` desnudos ni `print` fuera de la presentación.
- [ ] `stdout` solo lleva el resultado; `stderr`, el diagnóstico.
- [ ] Los códigos de salida son `0`, `1`, `2` o `130`.
- [ ] `uv build` genera wheel y sdist; el punto de entrada está declarado.

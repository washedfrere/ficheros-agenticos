# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás documentos: formato, imports, errores, registro, hilos, ttk, empaquetado y recursos. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Runtime: Python 3.13.
- Producto: utilidad de escritorio.
- Interfaz: Tkinter + ttk.
- Tema: Olivar (`sistema-visual-normalizado/tkinter/tema.py`).
- Empaquetado: `uv` + `hatchling`; PyInstaller para el binario.
- Formato y lint: Ruff (formato y reglas) + mypy en modo estricto.
- Pruebas: pytest.

Si el proyecto cambia de toolkit, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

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
3. Módulos del proyecto (`dominio`, `interfaz`, `adaptadores`, `comun`).
4. Relativos del propio paquete.

```python
import tkinter as tk
from tkinter import ttk

from dominio.tareas import calcular_pendientes
from interfaz.tema import aplicar_tema

from .modelos_vista import ModeloTablero
```

- Imports absolutos desde `src/`; relativos solo dentro del mismo paquete y a un nivel.
- Sin comodines (`from x import *`).
- Sin imports de `tkinter` fuera de `app.py` e `interfaz/`.
- Sin dependencias circulares; si aparecen, se resuelve la estructura.

## Errores

- Se lanza `ErrorDeDominio` con un código estable y un mensaje en español.
- Prohibido `raise Exception`, `raise "error"` o errores sin mensaje.
- `except` específico y `raise ... from error` para conservar la causa.
- Prohibido el `except` desnudo y el `except Exception: pass`.
- En la interfaz, `ErrorDeDominio` se traduce a un `messagebox` con mensaje claro; la traza se registra, no se muestra.
- Un error inesperado no cierra la aplicación: se registra, se informa y se deja la ventana en un estado seguro.
- Las operaciones de fichero comprueban permisos y existencia antes de escribir.

```python
class ErrorDeDominio(Exception):
    """Error de negocio con código estable."""

    def __init__(self, codigo: str, mensaje: str) -> None:
        super().__init__(mensaje)
        self.codigo = codigo
```

## Registro

- Prohibido `print`; se usa `logging` con un manejador a fichero.
- El fichero de registro vive en `%LOCALAPPDATA%\<producto>\registro.log` o `~/.local/state/<producto>/registro.log`.
- Formato con fecha, nivel, evento y `request_id` si existe; sin datos personales.
- Niveles: `DEBUG` en desarrollo, `INFO` para flujo, `WARNING` para lo recuperable, `ERROR` para lo que requiere atención.
- Se registran eventos, no frases: `registro.info("tarea.creada", tarea_id=tarea.id)`.
- Nunca se registran secretos, tokens, correos, teléfonos, nombres completos ni el contenido de los formularios.

## Tkinter y ttk

- Un solo hilo para Tk: los widgets se crean, modifican y destruyen en el hilo principal.
- Un hilo de trabajo no toca widgets: deja el resultado en una `queue.Queue` y el hilo de Tk la consume con `after`.
- Nada bloqueante en el callback: las operaciones largas se lanzan a un hilo o a un proceso.
- Sin `time.sleep` en la interfaz; para retardos, `after`; para esperas, un `Event`.
- `StringVar`, `IntVar` y `BooleanVar` se declaran una vez y se actualizan desde el hilo de Tk.
- Los callbacks se conectan con `command=` o `bind` y delegan en un caso de uso; no contienen reglas.
- El cierre (`WM_DELETE_WINDOW`) cancela hilos, cierra recursos y destruye la raíz; no se deja un hilo no-daemon vivo.
- Los widgets usan estilos de `tema.py`; ningún color literal fuera de ese módulo.
- La fuente se registra una vez al arrancar; si Abel no está disponible, se usa la familia de respaldo.
- Los recursos se cargan con `importlib.resources`; no se usan rutas relativas al directorio de trabajo.
- En HiDPI, se deja que Tk escale; no se fijan tamaños absolutos para el texto.

## Empaquetado

- `pyproject.toml` con `hatchling`; sin `setup.py`.
- `[project.gui-scripts]` para que Windows no abra una consola: `mi-app = "mi_app.app:main"`.
- `uv build` genera el wheel y el sdist; la CI lo ejecuta.
- PyInstaller se usa solo para el binario: `--windowed`, icono de `recursos/`, datos de `abel/` y `recursos/` declarados, sin consola.
- La ruta de los recursos se resuelve igual en desarrollo y en el binario (`sys._MEIPASS` solo dentro de una función de recursos, nunca repartido por el código).
- La versión se lee con `importlib.metadata.version` o se declara en `pyproject.toml`; no se duplica.

## Interfaz

- La interfaz usa el binding de Olivar; no se inventan colores, fuentes ni estilos.
- Los textos visibles van en español y en caja de frase.
- El foco es visible; los objetivos táctiles se consiguen con `padding` y altura de fila.
- Los estados no se comunican solo por color: se añade texto o icono.
- No se usan `tkinter` clásico para controles que tengan equivalente `ttk`, salvo `Canvas` o `Text` justificados.

## Ejemplo

Incorrecto:

```python
import tkinter as tk

def cargar() -> None:
    boton.config(state="disabled")
    datos = leer_fichero_lento()
    tabla.insert("", "end", values=datos)
```

Correcto:

```python
def al_pulsar_cargar(self) -> None:
    """Lanza la carga en segundo plano y actualiza la tabla en el hilo de Tk."""
    self.boton_cargar.config(state="disabled")
    lanzar_en_segundo_plano(self._cargar, self._mostrar)


def _mostrar(self, filas: list[Fila]) -> None:
    self.tabla.insert("", "end", values=filas)
```

## Verificación

- [ ] Ruff y mypy pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `Any`, `# type: ignore` sin motivo, `print` ni `except` desnudos.
- [ ] El registro es a fichero, sin datos personales.
- [ ] Tkinter solo aparece en `app.py` e `interfaz/`; los hilos no tocan widgets.
- [ ] Ningún color literal fuera de `tema.py`; Abel o su respaldo.
- [ ] `uv build` y el binario de PyInstaller arrancan sin consola.

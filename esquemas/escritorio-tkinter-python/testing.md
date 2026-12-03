# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En una aplicación de escritorio se verifica el dominio, los modelos de vista, los callbacks y un humo de interfaz; no se persigue el píxel exacto.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Dominio, modelos de vista y callbacks con dobles |
| Integración | Una minoría | `pruebas/integracion/` | Arranque de Tk, ficheros temporales y configuración |
| Humo de interfaz | Uno o dos | `pruebas/integracion/` | La ventana se crea, aplica el tema y responde a una acción |

La suite obligatoria es unidad + integración. El humo de interfaz se ejecuta en Windows y, en Linux, con `pytest-xvfb`.

## Qué se prueba

- Las reglas de dominio y sus bordes: cero, negativo, vacío, límite, `None`, duplicado.
- Los modelos de vista: qué datos exponen, qué estado cambian y qué texto generan.
- Los callbacks: que leen el estado, llaman al caso de uso y actualizan la vista sin bloquear.
- El contrato de error: `ErrorDeDominio` se traduce a un `messagebox` y no a una traza.
- Los hilos: el resultado llega por la cola y se pinta en el hilo de Tk.
- La configuración: precedencia, validación y valores por defecto.
- Los recursos: el icono y las imágenes se cargan desde `recursos/`.
- El tema: `aplicar_tema` no falla y deja los estilos registrados.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- Los internals de Tkinter ni del gestor de ventanas.
- El píxel exacto, el color medido o la posición absoluta.
- El texto completo de un `messagebox`; se comprueba que se invocó y con qué mensaje.
- Detalles privados: se prueba la API pública, no la función auxiliar.
- El binario de PyInstaller en cada *pull request*; se prueba en la entrega.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/<paquete>/dominio/` | 90 % | 85 % |
| `src/<paquete>/interfaz/modelos_vista.py` | 90 % | 85 % |
| `src/` completo | 85 % | 80 % |

Se excluyen `__init__.py`, configuración, `app.py`, `tema.py` (binding visual) y código generado. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin diálogos reales, sin red y sin reloj real.
- Aislada: cada prueba crea su raíz Tk y la destruye; ninguna depende del orden.
- Limpieza después de cada prueba: `raiz.destroy()`, variables de entorno, mocks y temporales.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de interfaz se marcan con `@pytest.mark.ui`.
- Configuración de pytest:

```toml
[tool.pytest.ini_options]
python_files = ["prueba_*.py"]
python_functions = ["prueba_*"]
testpaths = ["pruebas"]
markers = ["ui: requiere pantalla o xvfb"]
```

## Ejemplo

```python
import tkinter as tk

import pytest

from interfaz.modelos_vista import ModeloTablero
from interfaz.tema import PALETA, aplicar_tema


def prueba_cuenta_tareas_pendientes() -> None:
    modelo = ModeloTablero(tareas=[])

    assert modelo.pendientes == 0


@pytest.mark.ui
def prueba_la_ventana_aplica_el_tema() -> None:
    raiz = tk.Tk()
    raiz.withdraw()

    aplicar_tema(raiz)

    assert raiz.cget("background") == PALETA["fondo"]

    raiz.destroy()
```

## Integración e interfaz

- Se usa una raíz `Tk()` oculta (`withdraw`) y se destruye en el `finally`.
- No se llama a `mainloop`; se usan `update_idletasks` y llamadas directas a callbacks.
- Los diálogos se simulan con `monkeypatch` sobre `messagebox`.
- Los hilos se prueban con un `Event` y una cola; no se duerme el hilo principal.
- Los ficheros se escriben en `tmp_path`; no se toca el `$HOME` real.
- La configuración se prueba con un `XDG_CONFIG_HOME` o `APPDATA` temporal.
- En Linux, `pytest-xvfb` arranca un servidor X virtual; en Windows, la sesión de CI ya tiene pantalla.

## Comandos

```bash
uv run pytest
uv run pytest -m "not ui"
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
- [ ] Los modelos de vista y los callbacks tienen prueba.
- [ ] El contrato de error y los hilos tienen prueba.
- [ ] Hay un humo de interfaz que aplica el tema y crea la ventana.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

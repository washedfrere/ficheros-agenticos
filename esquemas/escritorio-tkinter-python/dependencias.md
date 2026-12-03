# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y dónde viven la configuración y los secretos. Una aplicación de escritorio se distribuye a otras máquinas; cada dependencia es un coste de instalación y de tamaño del binario. Esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero la biblioteca estándar (`tkinter`, `ttk`, `pathlib`, `tomllib`, `json`, `csv`, `logging`) y solo entonces un paquete externo.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | Biblioteca estándar, incluido `tkinter`/`ttk` |
| Desarrollo | `pytest`, `pytest-cov`, `pytest-xvfb`, `ruff`, `mypy`, `pip-audit`, `hatchling`, `pyinstaller` |
| Empaquetado | `pyinstaller` para el binario; `hatchling` para el wheel |

`tkinter` forma parte de Python, pero en algunas distribuciones de Linux se instala aparte (`python3-tk`). Se documenta como requisito del sistema, no como dependencia del proyecto.

## Procedimiento de alta

1. Comprobar que la biblioteca estándar no lo cubre.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia, el impacto en el binario y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este documento.
4. Fijar la versión en `pyproject.toml`, actualizar `uv.lock` y commitear el lockfile.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Tamaño | ≤ 5 MB descomprimido y sin dependencias pesadas |
| Dependencias transitivas | ≤ 5 directas |
| Seguridad | `pip-audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos o `py.typed`; si no, se justifica |

## Dependencias aprobadas

| Paquete | Ámbito | Motivo |
|---|---|---|
| `pytest` + `pytest-cov` | Desarrollo | Pruebas y cobertura |
| `pytest-xvfb` | Desarrollo | Interfaz en Linux sin pantalla |
| `ruff` | Desarrollo | Formato y lint |
| `mypy` | Desarrollo | Tipos |
| `pip-audit` | Desarrollo | Auditoría de dependencias |
| `hatchling` | Desarrollo | Construcción del paquete |
| `pyinstaller` | Empaquetado | Binario de escritorio |

`Pillow` no está aprobado por defecto: entra solo si se necesitan JPEG, redimensionado o transparencias que `PhotoImage` no cubre. `customtkinter`, `ttkbootstrap` y similares no se usan: el tema propio es Olivar.

## Sustituibles

No se instalan sin justificación: la plataforma o la biblioteca estándar ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `customtkinter` / `ttkbootstrap` | `ttk` + `tema.py` de Olivar |
| `Pillow` | `PhotoImage` para PNG/GIF; `Pillow` solo para JPEG o escalado avanzado |
| `requests` | `urllib.request` o `httpx` solo para HTTP avanzado |
| `python-dotenv` | Variables de entorno y `tomllib` |
| `loguru` | `logging` estándar |
| `pydantic` | `dataclass` + validación manual para entradas pequeñas |
| `pyqt` / `pyside` | Tkinter, salvo que el proyecto requiera otra cosa y se justifique |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- Las versiones de runtime se fijan con rangos compatibles; el lockfile decide la exacta.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `uv tree` y `pip-audit` se revisan antes de cada entrega.
- El paquete declara `requires-python` y no se instala en versiones no soportadas.

## Configuración

- `.env.example` se versiona con nombres, comentarios y valores inocuos; nunca con valores reales.
- `.env` y sus variantes locales están en `.gitignore`.
- La configuración se resuelve con la precedencia `interfaz > entorno > fichero TOML > valores por defecto`.
- El fichero TOML vive en `$XDG_CONFIG_HOME/<producto>/config.toml` (o `~/.config/...`; en Windows, `%APPDATA%\<producto>\config.toml`) y se lee con `tomllib`.
- Las claves del TOML usan `snake_case` y se corresponden con los campos de la configuración.
- La configuración se valida al arrancar; un valor inválido produce un mensaje claro y no deja la ventana a medias.
- Los secretos no se guardan en el TOML: se leen de variables de entorno o del gestor del sistema.

## Ejemplo

Incorrecto: añadir `Pillow` para mostrar un PNG que `PhotoImage` ya abre.

```python
from PIL import Image, ImageTk

imagen = ImageTk.PhotoImage(Image.open("logo.png"))
```

Correcto: `PhotoImage` de Tkinter.

```python
import tkinter as tk

imagen = tk.PhotoImage(file="logo.png")
```

Incorrecto: `customtkinter` para tener un botón oscuro.

Correcto: `ttk.Button(style="Principal.TButton")` con el tema de Olivar.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en las pruebas ni en el historial.
- [ ] El impacto en el tamaño del binario está medido o justificado.

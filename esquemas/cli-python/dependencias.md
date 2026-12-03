# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y dónde viven la configuración y los secretos. Una CLI se instala en el entorno de otra persona; cada dependencia es un coste de instalación y de mantenimiento. Esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero la biblioteca estándar (`argparse`, `pathlib`, `tomllib`, `json`, `csv`, `subprocess`) y solo entonces un paquete externo.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | Solo biblioteca estándar |
| Desarrollo | `pytest`, `pytest-cov`, `ruff`, `mypy`, `pip-audit`, `hatchling` |
| Infraestructura | Ninguna; el empaquetado usa `hatchling` |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que la biblioteca estándar no lo cubre.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia, el impacto en instalación y la auditoría.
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
| `ruff` | Desarrollo | Formato y lint |
| `mypy` | Desarrollo | Tipos |
| `pip-audit` | Desarrollo | Auditoría de dependencias |
| `hatchling` | Desarrollo | Construcción del paquete |

`argparse` no es una dependencia: es la biblioteca estándar. No se aprueba un parser externo sin medir el coste y justificarlo.

## Sustituibles

No se instalan sin justificación: la plataforma o la biblioteca estándar ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `click` / `typer` | `argparse`; solo se justifican si la CLI crece mucho y el equipo los domina |
| `rich` | Texto plano y, si hace falta, color ANSI controlado |
| `requests` | `urllib.request` o `httpx` solo para HTTP avanzado |
| `python-dotenv` | Variables de entorno y `tomllib` para configuración |
| `loguru` | `logging` estándar |
| `pydantic` | `dataclass` + validación manual para entradas pequeñas |
| `colorama` | `NO_COLOR` y detección de TTY; solo si Windows lo exige |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- Las versiones de runtime se fijan con rangos compatibles; el lockfile decide la exacta.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `uv tree` y `pip-audit` se revisan antes de cada entrega.
- El paquete declara `requires-python` y no se instala en versiones no soportadas.

## Configuración

- `.env.example` se versiona con nombres, comentarios y valores inocuos; nunca con valores reales.
- `.env` y sus variantes locales están en `.gitignore`.
- La configuración se resuelve con la precedencia `flags > entorno > fichero TOML > valores por defecto`.
- El fichero TOML vive en `$XDG_CONFIG_HOME/<comando>/config.toml` o `~/.config/<comando>/config.toml`; en Windows, en `%APPDATA%\<comando>\config.toml`. Se lee con `tomllib`.
- Las claves del TOML usan `snake_case` y se corresponden con las opciones largas.
- La configuración se valida al arrancar; un valor inválido produce un error claro y código `1`.
- Los secretos no se guardan en el TOML: se leen de variables de entorno o del gestor del sistema.

## Ejemplo

Incorrecto: añadir `click` para dos subcomandos.

```python
import click

@click.group()
def cli() -> None:
    pass
```

Correcto: `argparse` de la biblioteca estándar.

```python
import argparse

def crear_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="mi-cli")
    subparsers = parser.add_subparsers(dest="comando", required=True)
    subparsers.add_parser("importar", help="Importa un fichero")
    return parser
```

Incorrecto: `rich` para imprimir una línea.

Correcto: `print` en la presentación y color ANSI solo si hay TTY y no existe `NO_COLOR`.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en las pruebas ni en el historial.
- [ ] La configuración respeta la precedencia y valida al arrancar.

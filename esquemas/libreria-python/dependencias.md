# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y cómo se publica el paquete. Una librería instala sus dependencias en el entorno de otras personas; cada una es un coste y un riesgo que se propaga. Esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero la biblioteca estándar y, si hace falta una dependencia opcional, se declara como extra y se importa de forma diferida.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | Biblioteca estándar |
| Desarrollo | `pytest`, `pytest-cov`, `ruff`, `mypy`, `pip-audit`, `hatchling` |
| Publicación | `uv build` y `uv publish`; no se instala `twine` por defecto |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que la biblioteca estándar no lo cubre.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia, el impacto en la instalación y la auditoría.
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
| `hatchling` | Desarrollo | Construcción del wheel y sdist |

No hay dependencias de runtime aprobadas. Una dependencia opcional se declara como extra (`[project.optional-dependencies]`) y se importa dentro de la función que la necesita.

## Sustituibles

No se instalan sin justificación: la plataforma o la biblioteca estándar ya lo resuelven.

| Paquete | Sustituto |
|---|---|
| `requests` | `urllib.request` o `httpx` solo si la librería necesita HTTP |
| `python-dotenv` | El consumidor gestiona su entorno; la librería no lee `.env` |
| `loguru` | `logging` estándar, sin configurar manejadores |
| `pydantic` | `dataclass` + validación manual para modelos pequeños |
| `attrs` | `dataclass` |
| `click` / `typer` | La librería no es una CLI |
| `typing_extensions` | Solo si una API de tipos no existe en el mínimo soportado |

## Versiones y actualizaciones

- `uv.lock` se versiona siempre; la CI instala con `uv sync --frozen`.
- `requires-python` declara el rango soportado; se prueba el mínimo y el máximo.
- Las dependencias de desarrollo se fijan con rangos compatibles; el lockfile decide la exacta.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `uv tree` y `pip-audit` se revisan antes de publicar.
- Una versión publicada no se reescribe; se publica un parche.

## Publicación

- `uv build` genera wheel y sdist; se inspecciona el contenido antes de publicar.
- `uv publish` usa un token del entorno (`UV_PUBLISH_TOKEN`) o trusted publishing; nunca un token en el repositorio.
- El wheel incluye `py.typed`, la licencia y solo los ficheros del paquete.
- El sdist incluye el código, el README, el CHANGELOG y la licencia; no incluye pruebas, `.venv`, secretos ni cachés.
- La versión y el `CHANGELOG.md` coinciden con el artefacto.
- El paquete se instala en un entorno limpio (`uv venv` + `uv pip install dist/*.whl`) antes de publicar.

## Configuración

- La librería no lee `.env` ni variables de entorno de la aplicación; recibe la configuración por argumento o por objeto.
- Los extras se documentan con su comando de instalación: `pip install "mi-libreria[rapido]"`.
- La única variable de entorno propia es la del token de publicación, y solo en CI.
- No hay configuración global mutable; dos importaciones no comparten estado.

## Ejemplo

Incorrecto: añadir `requests` como dependencia obligatoria para una llamada opcional.

```toml
[project]
dependencies = ["requests>=2"]
```

Correcto: extra opcional y error claro si falta.

```toml
[project.optional-dependencies]
http = ["httpx>=0.27"]
```

```python
def descargar(url: str) -> bytes:
    try:
        import httpx
    except ImportError as error:
        raise ErrorDeDependencia(
            "extra.http",
            'Instala el extra: pip install "mi-libreria[http]"',
        ) from error
    return httpx.get(url, timeout=10).content
```

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Toda dependencia opcional está declarada como extra y se importa de forma diferida.
- [ ] `uv.lock` está commiteado y la instalación usa `uv sync --frozen`.
- [ ] El wheel y el sdist no contienen secretos, pruebas ni cachés.
- [ ] `uv build` y la instalación en entorno limpio pasan antes de publicar.
- [ ] Ningún secreto aparece en el código, en las pruebas ni en el historial.

# Seguridad

Qué decide: qué superficie expone la librería, qué datos procesa y cómo se publica sin comprometer el paquete. Una librería se instala en el entorno de otras personas; un fallo se propaga a todos sus proyectos. Cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | API, documentación, ejemplos | Se publica con revisión |
| Interno | Implementación, claves de configuración | No se exporta |
| Personal | Datos que el usuario pasa a la API | Minimizar, no registrar y no retener |
| Sensible | Tokens de PyPI, credenciales, claves | Nunca en el repositorio ni en los artefactos |

Ante la duda, se trata como sensible.

## Principios

1. **Superficie mínima:** solo se exporta lo necesario; lo demás es privado.
2. **Sin efectos ocultos:** importar no lee, no escribe, no conecta y no ejecuta código del usuario.
3. **No confiar en la entrada:** se valida y se documentan los límites.
4. **No ejecutar datos:** prohibido `eval`, `exec`, `pickle` de datos no confiables y `subprocess` con `shell=True`.
5. **Publicar con identidad:** token con permisos mínimos, 2FA o trusted publishing.

## Publicación

- El token de PyPI se pasa por variable de entorno o por trusted publishing; nunca en `pyproject.toml`, `.pypirc`, `uv.lock` ni el historial.
- Si el token se filtra, se revoca y se revisan las versiones publicadas.
- El nombre del paquete se comprueba antes de publicar para evitar typosquatting; el nombre y el propietario son estables.
- `uv build` genera wheel y sdist; se inspecciona el contenido antes de publicar (sin ficheros locales, secretos ni `__pycache__`).
- La publicación se hace desde CI con un entorno protegido y revisión; no desde una máquina personal sin 2FA.
- Una versión publicada no se reescribe; si hay un error, se publica un parche.

## Código y entrada

- La API valida tipos, rangos y tamaños; los límites se documentan y se prueban.
- Las rutas que recibe la API se resuelven y se comprueban contra el directorio permitido cuando la librería lee ficheros.
- Las expresiones regulares que procesan entrada externa tienen límites o se evitan para entradas grandes.
- La deserialización solo acepta formatos seguros (`json`, `tomllib`); no se usa `pickle` ni `marshal` con datos externos.
- La librería no descarga código ni ejecuta plantillas de usuario; si lo hace, se documenta y se aísla.
- Los errores no incluyen rutas internas, credenciales ni el contenido completo de la entrada.

## Dependencias y cadena de suministro

- Sin dependencias de runtime salvo justificación; los extras son opcionales y se documentan.
- `pip-audit` sin vulnerabilidades altas ni críticas antes de publicar.
- `uv.lock` se versiona; la CI instala con `uv sync --frozen`.
- Las dependencias nuevas se revisan por licencia, mantenimiento y scripts de instalación.
- La librería no importa una dependencia opcional al cargar; lo hace dentro de la función y con un error claro si falta.
- El sdist incluye solo lo necesario; no se empaquetan pruebas, `.venv`, secretos ni ficheros de desarrollo.

## Datos y registro

- La librería no registra datos personales ni parámetros completos; registra el evento y el identificador.
- No configura `logging` ni escribe en `stdout`/`stderr`; el consumidor decide.
- No retiene datos entre llamadas ni usa estado global mutable.
- Si la API recibe datos sensibles, se documenta que el consumidor es responsable del almacenamiento.
- Los ejemplos y pruebas usan datos sintéticos, nunca reales.

## Ejemplo ligero: leer un fichero

Incorrecto:

```python
def leer_configuracion(ruta: str) -> dict[str, object]:
    with open(ruta, "rb") as fichero:
        return pickle.load(fichero)
```

Correcto:

```python
def leer_configuracion(ruta: Path, raiz_permitida: Path) -> dict[str, object]:
    destino = ruta.resolve()
    if not destino.is_relative_to(raiz_permitida.resolve()):
        raise ErrorDeRuta("ruta.fuera_de_raiz", "La ruta sale del directorio permitido.")
    with destino.open("rb") as fichero:
        return tomllib.load(fichero)
```

| Mal | Bien |
|---|---|
| `pickle` con datos externos | `json` o `tomllib` |
| `eval` de una expresión | Parser propio o `ast.literal_eval` con límites |
| `shell=True` con entrada del usuario | Lista de argumentos |
| Token de PyPI en `.pypirc` | Variable de entorno o trusted publishing |
| `print` de datos | `logging` del consumidor |

## Incidentes

1. Contener: revocar el token de publicación y retirar la versión si es necesario.
2. Evaluar: qué versiones, qué usuarios y qué datos.
3. Publicar un parche y avisar en `CHANGELOG.md`.
4. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] No hay secretos en el repositorio, el wheel ni el sdist.
- [ ] La publicación usa token del entorno o trusted publishing con 2FA.
- [ ] La API valida entrada y documenta límites.
- [ ] No hay `eval`, `exec`, `pickle` ni `shell=True` con datos externos.
- [ ] `pip-audit` y el lockfile están al día.
- [ ] Importar la librería no tiene efectos secundarios.
- [ ] Los errores no filtran rutas internas ni datos completos.

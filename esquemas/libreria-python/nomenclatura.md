# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; en una librería, además, el nombre público es un contrato que no se puede cambiar sin versión mayor.

## Idioma

- Identificadores, módulos, docstrings y documentación: **español**.
- Nombres de Python, PyPI y estándares conservan su forma original: `dataclass`, `Protocol`, `TypeVar`, `py.typed`, `semver`.
- Prohibido mezclar idiomas en un mismo identificador: `get_fecha`, `fecha_utils` y `format_date` son incorrectos.
- Sin tildes ni `ñ` en identificadores ni rutas: `anio`, `numero`, `senal`, `diseno`. En la documentación, ortografía completa.

## Ficheros y carpetas

- Paquete en `snake_case`, sin guiones: `mi_libreria/`.
- Nombre de distribución en `kebab-case` si se publica: `mi-libreria`.
- Un concepto público por módulo: `fechas.py`, `dinero.py`.
- Implementación privada en `_interno/`, con módulos por acción: `parseo.py`, `zonas.py`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `__init__.py` | API pública y `__all__` |
| `py.typed` | Marca de tipado para el wheel |
| `tipos.py` | Tipos públicos compartidos |
| `<concepto>.py` | Un concepto público |
| `_interno/<accion>.py` | Implementación privada |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |
| `prueba_api.py` | Contrato de la API pública |

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `snake_case`, sustantivo | `total_lineas` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_LINEAS` |
| Función | `snake_case`, verbo | `calcular_total` |
| Booleano | `es_` / `hay_` / `tiene_` / `puede_` | `es_valido`, `hay_error` |
| Clase | `PascalCase`, sustantivo | `RangoFechas` |
| Tipo o alias | `PascalCase` | `IdPedido` |
| Protocolo | `PascalCase`, sin prefijo | `Repositorio` |
| Privado | `_` delante | `_parsear_fecha` |
| Excepción | `PascalCase` + `Error` | `ErrorDeRango` |
| Test | `prueba_` + comportamiento | `prueba_devuelve_cero` |
| Extra | `kebab-case` | `pandas`, `rapido` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `json`, `http`, `uuid`, `sha`, `utf`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res` están prohibidas.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_valido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `cargar_lineas`, no `hacer_fetch`.
- Singular para un elemento, plural para una colección: `linea` / `lineas`; `fecha` / `fechas`.
- La unidad va en el nombre cuando no es obvia: `tiempo_ms`, `tamano_bytes`, `precio_centimos`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_lineas`, `obj_fecha`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases, solo la primera letra del acrónimo: `ClienteHttp`, `UrlBase`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.

## API pública

- `__all__` enumera exactamente lo que se exporta; lo que no está, es privado.
- Un nombre público no cambia sin versión mayor; si cambia, se documenta en `CHANGELOG.md`.
- Un nombre privado empieza por `_` y no aparece en `__all__`.
- Las firmas públicas usan tipos de `collections.abc` y de `typing`, no `Any`.
- Los parámetros con nombre se documentan; los posicionales se usan solo cuando el orden es evidente.
- Las excepciones públicas heredan de una base del paquete (`ErrorDeMiLibreria`) y documentan cuándo se lanzan.
- Los extras se nombran en `kebab-case` y se documentan: `pip install "mi-libreria[rapido]"`.

## Versionado

- La versión sigue semver: `MAYOR.MENOR.PARCHE`.
- Mayor: cambio incompatible de API o de comportamiento documentado.
- Menor: nueva funcionalidad compatible.
- Parche: corrección compatible.
- La versión vive en `pyproject.toml`; el código la lee con `importlib.metadata.version`.
- `CHANGELOG.md` tiene una sección por versión, con «Añadido», «Cambiado», «Corregido» y «Eliminado».

## Glosario

| Término | Definición |
|---|---|
| `API pública` | Lo que se puede importar y de lo que se responsabiliza la librería |
| `interno` | Implementación que puede cambiar sin aviso |
| `extra` | Dependencia opcional instalada con `paquete[extra]` |
| `contrato` | Firma, tipos y comportamiento documentado de la API |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/`.
- El contrato de la API vive en `pruebas/api/prueba_api.py`.
- Sin nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de API importan solo desde el paquete, nunca desde `_interno/`.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `calcular_total` | `calcTot` | Abreviatura |
| `es_valido` | `valid` | Idioma y booleano |
| `RangoFechas` | `FechasManager` | Sufijo genérico |
| `_parsear_fecha` | `parsear_fecha_interno` | Privado sin guion |
| `mi-libreria` | `Mi_Libreria` | Nombre de distribución |
| `prueba_devuelve_cero` | `test_3` | Nombre de prueba |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Paquete en `snake_case`; distribución en `kebab-case`.
- [ ] `__all__` coincide con la API pública y lo privado empieza por `_`.
- [ ] Los nombres públicos siguen semver y están en `CHANGELOG.md`.
- [ ] Cada término de dominio nuevo está en el glosario.

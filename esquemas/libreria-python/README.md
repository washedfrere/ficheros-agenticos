# Ficheros Agénticos — Esquema librería (Python)

Base documental autocontenida para **librerías y paquetes publicables en Python**. Define la estructura, el estilo y las convenciones que debe seguir un agente; **no incluye andamiaje ejecutable**: el código, la configuración y la publicación los decide cada proyecto. Se copia el contenido de esta carpeta en la raíz del proyecto y se aplica el estándar.

Este esquema forma parte del catálogo [Ficheros Agénticos](https://github.com/washedfrere/ficheros-agenticos). El repositorio se versiona globalmente; el esquema no lleva versión propia.

El esquema no produce interfaz de usuario. La copia de `sistema-visual-normalizado/` se incluye como referencia de marca y **no se aplica**: una librería no tiene CSS, tokens ni componentes.

## Cómo se usa

1. Copia el contenido de esta carpeta en la raíz del proyecto (ver [Copiar el esquema](#copiar-el-esquema)).
2. Rellena el bloque [Perfil del proyecto](#perfil-del-proyecto) con el paquete, el rango de Python y el canal de publicación reales.
3. Pide al agente que lea **este README primero** y después solo el documento que corresponda a la tarea.
4. Al terminar, el agente recorre la [lista de aceptación](#lista-de-aceptación) y redacta el [informe de entrega](#informe-de-entrega).

> Regla de oro: una regla que no se puede comprobar en una revisión no es una regla. Se reescribe con un número, un ejemplo o se elimina.

## Alcance

- **Sí:** árbol del proyecto, límites de tamaño, nombres, docstrings, formato, dependencias, pruebas, compatibilidad, API pública, versionado, licencia y entrega.
- **No:** `pyproject.toml`, `uv.lock`, código del paquete, documentación de API, `CHANGELOG.md` ni dependencias instaladas. Eso depende de cada proyecto.
- El esquema es autocontenido: incluye sus diez documentos y su copia del sistema visual. No necesita leer nada del repositorio general.

## Orden de precedencia

Si dos reglas entran en conflicto, gana la de menor número. El orden no es jerarquía de importancia, sino de resolución: primero el alcance, después los límites duros de seguridad, luego *dónde* vive cada cosa, *cómo* se parte, *cómo* se llama, *cómo* se documenta y, por último, *cómo* se escribe.

| # | Fichero | Decide | Se lee cuando |
|---|---|---|---|
| 1 | `README.md` | Alcance, precedencia y aceptación | Siempre, antes de tocar código |
| 2 | [`seguridad.md`](seguridad.md) | Superficie pública, dependencias y datos; prevalece sobre las reglas técnicas | Se publica una versión, se añade una dependencia o se procesan datos |
| 3 | [`estructura.md`](estructura.md) | Dónde va cada artefacto y cuánto se anida | Se crea el proyecto, se añade un módulo o un extra |
| 4 | [`modularidad.md`](modularidad.md) | Tamaño de módulos y funciones; cuándo dividir | Se añade o se parte un fichero |
| 5 | [`nomenclatura.md`](nomenclatura.md) | Nombres de paquetes, módulos, API y pruebas | Se nombra cualquier cosa |
| 6 | [`comentarios.md`](comentarios.md) | Cabeceras, docstrings y comentarios | Se escribe documentación en el código |
| 7 | [`apariencia.md`](apariencia.md) | Ruff, imports, errores, registro y compatibilidad | Se escribe el código y se formatea |
| 8 | [`dependencias.md`](dependencias.md) | Librerías permitidas, extras, configuración y publicación | Se añade una dependencia o se publica |
| 9 | [`testing.md`](testing.md) | Qué se prueba, estructura, matriz y cobertura | Se escribe o se revisa una prueba |
| 10 | [`entrega.md`](entrega.md) | Qué se reporta y cómo se autoverifica | Al terminar cualquier tarea |

`seguridad.md` es la única ampliación que se adelanta: prevalece sobre las reglas de los documentos 3 a 10.

## Perfil del proyecto

Único bloque que se edita al copiar el esquema. Si el proyecto cambia de backend de build o de rango de Python, se actualiza aquí y en la sección «Perfil del stack» de `apariencia.md`; el resto de reglas se mantiene.

```markdown
- Runtime: Python 3.11–3.13
- Producto: librería publicable
- Backend de build: hatchling
- Gestor de entorno: uv
- API pública: `src/<paquete>/__init__.py` con `__all__`
- Tipos: `py.typed` y anotaciones en toda la API
- Pruebas: pytest · matriz 3.11, 3.12, 3.13
- Formato y lint: Ruff + mypy
- Publicación: PyPI (o índice privado) con `uv build` y `uv publish`
- Interfaz: ninguna (copia visual de referencia)
- Idioma de identificadores, docstrings y documentación: español
```

## Documentos del esquema

```text
esquema/
├─ README.md
├─ estructura.md
├─ modularidad.md
├─ nomenclatura.md
├─ comentarios.md
├─ apariencia.md
├─ seguridad.md
├─ dependencias.md
├─ testing.md
├─ entrega.md
└─ sistema-visual-normalizado/
   ├─ sistema-visual.md
   ├─ tokens.css
   ├─ fuentes.css
   ├─ fonts/
   └─ licencias/
```

## Sistema visual

Este esquema **no tiene interfaz**. `sistema-visual-normalizado/` se copia como referencia de marca para documentación o una futura web del proyecto, pero no se aplican tokens ni CSS.

Si el proyecto publica una web de documentación, se aplica Olivar según [`sistema-visual.md`](sistema-visual-normalizado/sistema-visual.md) y se revisan los puntos visuales, que hoy se marcan `N/A`.

## Lista de aceptación

El agente recorre esta lista antes de dar una tarea por terminada. Si un punto no aplica, se marca `N/A` con el motivo; no se borra.

- [ ] Existen los diez documentos del esquema y solo se han editado los perfiles.
- [ ] Toda carpeta nueva está prevista en `estructura.md` y respeta la dirección de dependencias.
- [ ] Ningún módulo supera 250 líneas (400 con excepción) ni ninguna función 40.
- [ ] Anidamiento máximo de 3 niveles y 4 parámetros por función.
- [ ] Cada módulo tiene la cabecera de cuatro campos de `comentarios.md`.
- [ ] Los nombres cumplen `nomenclatura.md`, sin abreviaturas fuera de la lista permitida.
- [ ] No hay `Any`, `# type: ignore` sin código, `print` ni código comentado.
- [ ] Los imports están agrupados y ordenados por Ruff, sin comodines.
- [ ] La interfaz no aplica: no hay UI; la copia visual es solo de referencia.
- [ ] Toda dependencia nueva está justificada en `dependencias.md`, con licencia y `pip-audit`.
- [ ] No hay secretos en el código ni en el historial; la publicación usa un token del entorno.
- [ ] La API pública está documentada, tipada y cubierta por pruebas de contrato.
- [ ] La matriz de Python, la cobertura y `uv build` pasan; el wheel instala en un entorno limpio.
- [ ] Pasan `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy src`, `uv run pytest` y `uv build`.
- [ ] El informe de entrega está completo y sus comprobaciones coinciden con el estado final.

## Informe de entrega

El formato completo, las reglas y un ejemplo están en [`entrega.md`](entrega.md). En resumen: resultado, cambios, decisiones, comprobaciones, aceptación sobre 15 y pendiente. Se copia en la respuesta final; no se crea un fichero nuevo.

## Copiar el esquema

Copia el contenido en un proyecto nuevo:

```bash
cp -R ./. /ruta/al/proyecto/
```

En PowerShell:

```powershell
Copy-Item .\* ..\proyecto\ -Recurse -Force
```

Crea antes la carpeta de destino. Si el proyecto ya existe, **no lances el comando tal cual**: sobrescribe `README.md` y cualquier documento con el mismo nombre. Copia solo los que falten y fusiona el índice del README al principio. El sistema visual se copia completo.

## Mantenimiento

- Este esquema se mantiene en el repositorio general; las mejoras se proponen allí.
- No se editan copias locales: si un proyecto necesita una excepción, se documenta en su README y se propone en el repositorio si es reutilizable.
- Los ejemplos mandan sobre la prosa: ante duda, se copia el ejemplo.

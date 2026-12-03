# Ficheros Agénticos — Esquema escritorio Tkinter (Python)

Base documental autocontenida para **utilidades de escritorio en Python con Tkinter y ttk**. Define la estructura, el estilo y las convenciones que debe seguir un agente; **no incluye andamiaje ejecutable**: el código, el empaquetado y la configuración los decide cada proyecto. Se copia el contenido de esta carpeta en la raíz del proyecto y se aplica el estándar.

Este esquema forma parte del catálogo [Ficheros Agénticos](https://github.com/washedfrere/ficheros-agenticos). El repositorio se versiona globalmente; el esquema no lleva versión propia.

Este esquema **sí tiene interfaz**. La copia de `sistema-visual-normalizado/` incluye un binding real para `ttk` en `tkinter/`, con la paleta de Olivar y Abel en TTF. La interfaz no improvisa colores ni tipografías.

## Cómo se usa

1. Copia el contenido de esta carpeta en la raíz del proyecto (ver [Copiar el esquema](#copiar-el-esquema)).
2. Copia el binding visual a `src/<paquete>/interfaz/` (ver [Sistema visual](#sistema-visual)).
3. Rellena el bloque [Perfil del proyecto](#perfil-del-proyecto) con el paquete y el comando reales.
4. Pide al agente que lea **este README primero** y después solo el documento que corresponda a la tarea.
5. Al terminar, el agente recorre la [lista de aceptación](#lista-de-aceptación) y redacta el [informe de entrega](#informe-de-entrega).

> Regla de oro: una regla que no se puede comprobar en una revisión no es una regla. Se reescribe con un número, un ejemplo o se elimina.

## Alcance

- **Sí:** árbol del proyecto, límites de tamaño, nombres, docstrings, formato, dependencias, pruebas, hilos, ficheros locales, secretos, accesibilidad y entrega.
- **No:** `pyproject.toml`, `uv.lock`, `app.py`, widgets, tema visual, especificación de PyInstaller ni dependencias instaladas. Eso depende de cada proyecto.
- El esquema es autocontenido: incluye sus diez documentos y su copia del sistema visual. No necesita leer nada del repositorio general.

## Orden de precedencia

Si dos reglas entran en conflicto, gana la de menor número. El orden no es jerarquía de importancia, sino de resolución: primero el alcance, después los límites duros de seguridad, luego *dónde* vive cada cosa, *cómo* se parte, *cómo* se llama, *cómo* se documenta y, por último, *cómo* se escribe.

| # | Fichero | Decide | Se lee cuando |
|---|---|---|---|
| 1 | `README.md` | Alcance, precedencia y aceptación | Siempre, antes de tocar código |
| 2 | [`seguridad.md`](seguridad.md) | Ficheros, secretos, permisos y datos; prevalece sobre las reglas técnicas | Se leen ficheros, se guardan credenciales o se procesan datos de personas |
| 3 | [`estructura.md`](estructura.md) | Dónde va cada artefacto y cuánto se anida | Se crea el proyecto, se añade una vista |
| 4 | [`modularidad.md`](modularidad.md) | Tamaño de módulos y funciones; cuándo dividir | Se añade o se parte un fichero |
| 5 | [`nomenclatura.md`](nomenclatura.md) | Nombres de módulos, widgets, estilos y pruebas | Se nombra cualquier cosa |
| 6 | [`comentarios.md`](comentarios.md) | Cabeceras, docstrings y comentarios | Se escribe documentación en el código |
| 7 | [`apariencia.md`](apariencia.md) | Ruff, imports, errores, registro, hilos, ttk y empaquetado | Se escribe el código y se formatea |
| 8 | [`dependencias.md`](dependencias.md) | Librerías permitidas, altas, configuración y secretos | Se añade una dependencia o una variable de entorno |
| 9 | [`testing.md`](testing.md) | Qué se prueba, estructura y cobertura | Se escribe o se revisa una prueba |
| 10 | [`entrega.md`](entrega.md) | Qué se reporta y cómo se autoverifica | Al terminar cualquier tarea |

`seguridad.md` es la única ampliación que se adelanta: prevalece sobre las reglas de los documentos 3 a 10.

## Perfil del proyecto

Único bloque que se edita al copiar el esquema. Si el proyecto cambia de stack, se actualiza aquí y en la sección «Perfil del stack» de `apariencia.md`; el resto de reglas se mantiene.

```markdown
- Runtime: Python 3.13
- Producto: utilidad de escritorio
- Interfaz: Tkinter + ttk
- Tema: Olivar (binding `ttk` + Abel TTF)
- Empaquetado: uv + hatchling; PyInstaller para binario
- Pruebas: pytest
- Formato y lint: Ruff + mypy
- Idioma de identificadores, textos y documentación: español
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
   ├─ licencias/
   └─ tkinter/
      ├─ README.md
      ├─ tema.py
      └─ abel/
         ├─ Abel-Regular.ttf
         └─ LICENCIA.txt
```

## Sistema visual

El binding está en [`sistema-visual-normalizado/tkinter/`](sistema-visual-normalizado/tkinter/README.md). Es la única pieza de código del esquema: no genera la aplicación ni sustituye al andamiaje; solo fija la paleta, la fuente y los estilos. Incluye:

- `tema.py`: paleta, registro de Abel y estilos `ttk`.
- `abel/Abel-Regular.ttf`: fuente autoalojada.
- `abel/LICENCIA.txt`: SIL Open Font License 1.1.

Cópialo a la interfaz del proyecto:

```bash
cp -R sistema-visual-normalizado/tkinter/. src/<paquete>/interfaz/
```

Y aplícalo antes de crear widgets:

```python
import tkinter as tk

from interfaz.tema import aplicar_tema

raiz = tk.Tk()
aplicar_tema(raiz)
```

Reglas que el agente no puede saltarse:

- Ningún color literal fuera de `tema.py`; los widgets usan estilos o `PALETA`.
- Ningún estilo nuevo sin añadirlo a `tema.py` y a su README.
- La fuente se registra una vez al arrancar; si Abel no está disponible, se usa la familia de respaldo.
- Foco visible, contraste mínimo 4,5:1 y objetivos táctiles de al menos 44 px mediante `padding`.
- El tema no conoce el dominio ni los adaptadores.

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
- [ ] La interfaz usa solo el binding de Olivar; ningún color literal fuera de `tema.py`; la tipografía es Abel o su respaldo.
- [ ] Toda dependencia nueva está justificada en `dependencias.md`, con licencia y `pip-audit`.
- [ ] No hay secretos en el código ni en el historial, y `.env.example` no contiene valores.
- [ ] Los datos personales se minimizan, no se registran y tienen retención definida si se guardan.
- [ ] Las pruebas cubren dominio, modelos de vista, errores y un humo de interfaz; el umbral se cumple.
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

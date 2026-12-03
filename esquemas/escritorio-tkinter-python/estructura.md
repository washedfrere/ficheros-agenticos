# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Una aplicación de escritorio tiene cuatro piezas separadas: el **arranque** que crea la ventana, la **interfaz** que pinta y reacciona, el **dominio** que decide y los **adaptadores** que tocan el sistema (ficheros, red, configuración). Tkinter vive solo en `app.py` e `interfaz/`; el dominio no sabe que existe una ventana.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ pyproject.toml
├─ uv.lock
├─ .env.example                    # nombres y valores inocuos, sin secretos
├─ src/
│  └─ <paquete>/
│     ├─ __init__.py
│     ├─ app.py                    # raíz Tk, tema, ventana y mainloop
│     ├─ interfaz/
│     │  ├─ ventana.py             # composición de la ventana principal
│     │  ├─ vistas/                # una vista por pantalla o panel
│     │  ├─ componentes/           # widgets reutilizables
│     │  ├─ modelos_vista.py       # estado de presentación, sin Tk
│     │  ├─ tareas.py              # hilos y cola hacia el hilo de Tk
│     │  ├─ tema.py                # copia del binding de Olivar
│     │  └─ abel/
│     │     └─ Abel-Regular.ttf
│     ├─ dominio/
│     │  ├─ modelos.py             # dataclasses y tipos
│     │  └─ reglas.py              # reglas puras
│     ├─ adaptadores/              # ficheros, red, configuración
│     ├─ comun/                    # utilidades puras sin dominio
│     └─ recursos/                 # iconos e imágenes de la app
├─ pruebas/
│  ├─ unidad/
│  ├─ integracion/
│  └─ apoyo/
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  └─ adr/                         # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/     # copia de referencia; incluye el binding Tk
```

### Variante de una sola ventana

Si la utilidad tiene una única pantalla, `vistas/` puede contener un solo módulo y `componentes/` solo aparece cuando hay un widget reutilizado. No se crean carpetas vacías.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/paquete/interfaz/vistas/x.py` = 4) |
| Profundidad en `pruebas/` | 5 niveles, para replicar la estructura |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `app.py` | 80 líneas; raíz, tema, ventana y `mainloop` |
| `interfaz/ventana.py` | 250 líneas; composición y eventos |
| Widget o componente | 40 líneas por método; si crece, se extrae |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/<paquete>/app.py` | Raíz Tk, tema, ventana principal y `mainloop` | Lógica de negocio |
| `src/<paquete>/interfaz/` | Vistas, componentes, modelos de vista y tema | Reglas de dominio, acceso a red |
| `src/<paquete>/dominio/` | Modelos, reglas y puertos; Python puro | `tkinter`, ficheros, red |
| `src/<paquete>/adaptadores/` | Ficheros, red, configuración, relojes | Widgets |
| `src/<paquete>/comun/` | Funciones puras: fechas, formato, validación genérica | Reglas de negocio |
| `src/<paquete>/recursos/` | Iconos, imágenes y datos empaquetados | Código |
| `pruebas/unidad/` | Dominio, modelos de vista y componentes sin ventana | Pantallas completas |
| `pruebas/integracion/` | Arranque de Tk, ficheros temporales, configuración | Lógica duplicada |
| `pruebas/apoyo/` | Constructores, fixtures y recursos de prueba | Código de producción |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |

## Dirección de dependencias

- `comun/` no importa de ninguna otra carpeta del proyecto.
- `dominio/` importa de `comun/` y de la biblioteca estándar; nunca de `interfaz/`, `adaptadores/` ni `app.py`.
- `interfaz/` importa de `dominio/`, `comun/` y modelos de vista; no accede a red ni a ficheros directamente.
- `adaptadores/` implementa los puertos y no importa `tkinter`.
- `app.py` compone la raíz, el tema, los adaptadores y la ventana; es el único que arranca `mainloop`.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de Tkinter

- **Un solo hilo para Tk:** todos los widgets se crean, modifican y destruyen en el hilo principal. Un hilo de trabajo solo puede comunicarse por una `queue.Queue` que el hilo de Tk consume con `after`.
- **Nada bloqueante en el hilo principal:** una descarga, una consulta o un cálculo largo se ejecuta en un hilo o proceso; el `mainloop` sigue respondiendo.
- **Sin `time.sleep` en la interfaz:** para retardos, `after`; para esperas, un hilo y un `Event`.
- **Cierre ordenado:** `WM_DELETE_WINDOW` cancela hilos, cierra recursos y destruye la raíz; no se deja un hilo no-daemon vivo.
- **Modelos de vista:** la vista lee un `dataclass` o un objeto de presentación; no calcula reglas de negocio.
- **Recursos:** las imágenes se cargan desde `recursos/` con una ruta resuelta por `importlib.resources`, no con una ruta relativa al directorio de trabajo.
- **Icono y empaquetado:** el icono de la ventana y el del ejecutable salen de `recursos/`; la ruta se resuelve igual en desarrollo y en el binario de PyInstaller.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por una carpeta con nombre de dominio (`dominio/importacion/`) o por un módulo con nombre de acción (`formatear_fecha.py`).

`comun/` es la única excepción y tiene límites: solo funciones puras, cada módulo nombrado por lo que hace y como máximo cinco ficheros. Si crece, se convierte en dominio.

## Ejemplo

Correcto:

```text
src/mi_app/
├─ app.py
├─ interfaz/
│  ├─ ventana.py
│  ├─ vistas/principal.py
│  ├─ componentes/tabla_tareas.py
│  ├─ modelos_vista.py
│  ├─ tareas.py
│  ├─ tema.py
│  └─ abel/Abel-Regular.ttf
├─ dominio/reglas.py
└─ adaptadores/ficheros.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/mi_app/dominio/ventana.py` | Tkinter dentro del dominio |
| `src/mi_app/interfaz/vistas/principal.py` con acceso a red | La vista no accede a red |
| `src/mi_app/interfaz/tema.py` con colores literales nuevos | El tema no se amplía sin documentarlo |
| `src/mi_app/app.py` con 400 líneas | El arranque no es fino |
| `src/mi_app/interfaz/abel/` sin licencia | La fuente se distribuye con su licencia |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] `app.py` no supera 80 líneas y no contiene reglas de negocio.
- [ ] Tkinter solo aparece en `app.py` e `interfaz/`.
- [ ] Los hilos no tocan widgets y el cierre es ordenado.

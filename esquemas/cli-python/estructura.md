# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Una CLI tiene cuatro piezas separadas: el **parser** que entiende la línea de comandos, los **comandos** que orquestan una acción, el **dominio** que decide y los **adaptadores** que tocan el sistema (ficheros, red, configuración). La presentación —qué se escribe en `stdout`, qué en `stderr` y con qué código se sale— vive en el borde, no en el dominio.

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
│     ├─ cli.py                    # argparse, despacho, salida y códigos
│     ├─ comandos/
│     │  ├─ __init__.py
│     │  └─ <comando>.py           # un subcomando por módulo
│     ├─ dominio/
│     │  ├─ modelos.py             # dataclasses y tipos
│     │  └─ reglas.py              # reglas puras
│     ├─ adaptadores/              # ficheros, red, configuración
│     └─ comun/                    # utilidades puras sin dominio
├─ pruebas/
│  ├─ unidad/
│  ├─ integracion/
│  └─ apoyo/
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  └─ adr/                         # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/     # copia de referencia; no se aplica
```

### Variante de un solo comando

Si la herramienta tiene un único comando, `comandos/` puede contener un solo módulo con el nombre de la acción. No se crea una carpeta por comando si solo hay uno; se mantiene `cli.py` fino y el comando en su módulo.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/paquete/adaptadores/fs/x.py` = 4) |
| Profundidad en `pruebas/` | 5 niveles, para replicar la estructura |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `cli.py` | 120 líneas; parser, despacho y presentación |
| `comandos/<comando>.py` | 250 líneas; si crece, se parte por caso de uso |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/<paquete>/cli.py` | Parser, subcomandos, ayuda, versión, salida y códigos | Reglas de negocio |
| `src/<paquete>/comandos/` | Un módulo por subcomando; orquesta dominio y adaptadores | `argparse`, `print` o `sys.exit` |
| `src/<paquete>/dominio/` | Modelos, reglas y puertos; Python puro | Ficheros, red, variables de entorno |
| `src/<paquete>/adaptadores/` | Sistema de ficheros, HTTP, configuración, relojes | Presentación |
| `src/<paquete>/comun/` | Funciones puras: fechas, formato, validación genérica | Reglas de negocio |
| `pruebas/unidad/` | Dominio, comandos y parser con dobles | Procesos reales |
| `pruebas/integracion/` | Ejecución del binario y sistema de ficheros temporal | Lógica duplicada |
| `pruebas/apoyo/` | Constructores, fixtures y ficheros de ejemplo | Código de producción |
| `scripts/` | Automatización puntual o de desarrollo | Lógica del comando |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |

## Dirección de dependencias

- `comun/` no importa de ninguna otra carpeta del proyecto.
- `dominio/` importa de `comun/` y de la biblioteca estándar; nunca de `comandos/`, `adaptadores/` ni `cli.py`.
- `comandos/` importa de `dominio/`, `adaptadores/` y `comun/`; devuelve un resultado o lanza un error de dominio.
- `cli.py` importa los comandos, define el parser y traduce resultados y errores a `stdout`, `stderr` y código de salida.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Contrato de terminal

- **`stdout`:** solo el resultado que el usuario pidió o que otra herramienta consume. Nada de logs, progreso ni adornos.
- **`stderr`:** diagnóstico, progreso, avisos y errores. Se puede silenciar con `--silencio`.
- **Códigos de salida:** `0` éxito, `1` fallo esperado (dominio, configuración, E/S), `2` uso incorrecto (argparse), `130` interrupción por `Ctrl-C`.
- **Modo máquina:** `--json` escribe un objeto JSON en `stdout` y no imprime adornos; los errores van a `stderr` con el mismo código.
- **Color:** solo si `stdout` es un TTY y no existe `NO_COLOR`; nunca en `--json` ni en ficheros.
- **Interactividad:** prohibida por defecto. Si un comando necesita preguntar, exige `--interactivo` y falla en un entorno no interactivo.
- **Configuración:** prioridad `flags > variables de entorno > fichero de configuración > valores por defecto`. El fichero vive en `$XDG_CONFIG_HOME/<comando>/config.toml` o `~/.config/<comando>/config.toml`; en Windows, en `%APPDATA%\<comando>\config.toml`.

## Reglas específicas de CLI

- `cli.py` no contiene lógica: construye el parser, despacha y presenta.
- `sys.exit` y `argparse.ArgumentParser.error` solo se usan en `cli.py`; los comandos devuelven un resultado o lanzan `ErrorDeDominio`.
- Las rutas se reciben como `pathlib.Path`, nunca como cadenas sueltas.
- Los comandos no leen `sys.argv`; reciben el `Namespace` ya parseado.
- Un comando no imprime: devuelve datos; `cli.py` decide cómo mostrarlos.
- El binario se instala con un punto de entrada (`project.scripts`) y se puede ejecutar con `uv run <comando>` en desarrollo.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por una carpeta con nombre de dominio (`dominio/importacion/`) o por un módulo con nombre de acción (`formatear_fecha.py`).

`comun/` es la única excepción y tiene límites: solo funciones puras, cada módulo nombrado por lo que hace y como máximo cinco ficheros. Si crece, se convierte en dominio.

## Ejemplo

Correcto:

```text
src/mi_cli/
├─ cli.py
├─ comandos/
│  ├─ importar.py
│  └─ exportar.py
├─ dominio/
│  ├─ modelos.py
│  └─ reglas.py
└─ adaptadores/
   └─ ficheros.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/mi_cli/comandos/importar.py` llamando a `sys.exit` | El comando no decide la salida |
| `src/mi_cli/dominio/ficheros.py` | E/S dentro del dominio |
| `src/mi_cli/cli.py` con 400 líneas | El parser no es fino |
| `src/mi_cli/comandos/importar.py` imprimiendo el resultado | La presentación no vive en el comando |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] `cli.py` no supera 120 líneas y no contiene reglas de negocio.
- [ ] Ningún comando imprime ni llama a `sys.exit`.

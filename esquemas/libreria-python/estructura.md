# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Una librería tiene tres piezas separadas: la **API pública** que se importa, la **implementación** que puede cambiar sin avisar y las **pruebas** que fijan el contrato. La API pública es pequeña y estable; la implementación vive detrás de nombres privados. No hay servidor, interfaz ni estado global.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ pyproject.toml
├─ uv.lock
├─ CHANGELOG.md                    # lo mantiene el proyecto
├─ src/
│  └─ <paquete>/
│     ├─ __init__.py               # API pública y __all__
│     ├─ py.typed                  # marca de tipado
│     ├─ tipos.py                  # tipos públicos compartidos
│     ├─ <modulo>.py               # un concepto público por módulo
│     └─ _interno/                 # implementación privada
├─ pruebas/
│  ├─ unidad/
│  ├─ api/                         # contrato de la API pública
│  ├─ integracion/                 # solo si hay un servicio externo
│  └─ apoyo/
├─ docs/
│  ├─ guias/                       # uso, recetas y migraciones
│  └─ adr/                         # decisiones: 0001-titulo.md
├─ scripts/                        # automatización de desarrollo
└─ sistema-visual-normalizado/     # copia de referencia; no se aplica
```

`CHANGELOG.md` y la licencia del proyecto los añade el proyecto; no forman parte del esquema. La licencia debe ser compatible con las dependencias y con el uso previsto.

### Variante con extras

Si la librería tiene dependencias opcionales, se declaran como extras en `pyproject.toml` (`[project.optional-dependencies]`) y se documentan en `docs/guias/`. El código importa la dependencia opcional dentro de la función que la necesita, con un error claro si falta.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/paquete/_interno/x.py` = 3) |
| Profundidad en `pruebas/` | 4 niveles |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| Módulo | 40–250 líneas |
| Función o método | 40 líneas |
| Parámetros | 4 |
| Anidamiento | 3 niveles |
| Complejidad ciclomática | 10 |
| `__init__.py` | 150 líneas; reexporta, no implementa |
| Símbolos públicos | 5 por módulo; `__init__` puede reexportar la API completa |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/<paquete>/__init__.py` | API pública, `__all__` y versión | Lógica de negocio |
| `src/<paquete>/<modulo>.py` | Un concepto público: funciones, clases y tipos | Código de otro concepto |
| `src/<paquete>/_interno/` | Implementación privada, helpers y adaptadores | Nombres que se exportan |
| `src/<paquete>/tipos.py` | Tipos públicos compartidos | Lógica |
| `pruebas/unidad/` | Comportamiento interno | Red real |
| `pruebas/api/` | Contrato de la API pública: imports, firmas y semver | Detalles privados |
| `pruebas/integracion/` | Servicios externos o extras | Lógica duplicada |
| `docs/guias/` | Uso, recetas y migraciones | Documentación generada |
| `scripts/` | Automatización de desarrollo o publicación | Código de la librería |

## Dirección de dependencias

- `_interno/` no importa de `__init__.py` ni de los módulos públicos.
- Los módulos públicos pueden importar de `_interno/` y de `tipos.py`.
- `__init__.py` importa y reexporta solo lo que forma la API; no implementa.
- `pruebas/` puede importar de todo, pero las de `api/` solo usan la API pública.
- `docs/` y `scripts/` no se importan desde la librería.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de una librería

- **Sin efectos al importar:** importar el paquete no lee ficheros, no abre conexiones, no configura logging y no lanza red.
- **Sin estado global mutable:** la configuración se pasa por argumento o se encapsula en un objeto.
- **API pequeña:** cada símbolo público tiene una razón; lo demás vive en `_interno/`.
- **Compatibilidad:** `requires-python` declara el rango; no se usa sintaxis más nueva que el mínimo soportado.
- **Tipos:** `py.typed` está incluido en el wheel; la API pública está anotada.
- **Versionado semántico:** la versión vive en `pyproject.toml`; el cambio de API se refleja en `CHANGELOG.md`.
- **Extras opcionales:** la dependencia se importa de forma diferida y el error explica qué extra instalar.
- **Sin `print`:** la librería no escribe en la salida estándar; usa `logging.getLogger(__name__)` sin configurar manejadores.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por un módulo público con nombre de concepto o por `_interno/<accion>.py`.

## Ejemplo

Correcto:

```text
src/mi_libreria/
├─ __init__.py
├─ py.typed
├─ tipos.py
├─ fechas.py
└─ _interno/
   └─ parseo.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/mi_libreria/__init__.py` con la implementación | La API no implementa |
| `src/mi_libreria/_interno/fechas.py` exportado en `__all__` | Lo privado no se exporta |
| `src/mi_libreria/fechas.py` con una conexión al importar | Efecto al importar |
| `src/mi_libreria/todo.py` con cinco conceptos | Un módulo, un concepto |
| `pruebas/api/` importando `_interno` | El contrato solo usa la API |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] `__init__.py` solo reexporta y no supera 150 líneas.
- [ ] Importar el paquete no tiene efectos secundarios.
- [ ] La API pública está en `__all__` y lo privado vive en `_interno/`.

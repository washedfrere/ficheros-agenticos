# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Una tarea programada tiene cuatro piezas separadas: el **arranque** que se ejecuta una vez, la **tarea** que orquesta el trabajo, el **dominio** que decide y los **adaptadores** que leen datos, guardan estado o avisan. No hay servidor permanente ni interfaz: el proceso termina y deja un código de salida.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ pyproject.toml
├─ uv.lock
├─ .env.example                    # nombres y valores inocuos, sin secretos
├─ .github/
│  └─ workflows/tarea.yml          # schedule + workflow_dispatch
├─ src/
│  └─ <paquete>/
│     ├─ __init__.py
│     ├─ __main__.py               # arranque, configuración y código de salida
│     ├─ configuracion.py          # entorno validado
│     ├─ tarea.py                  # orquestación del trabajo
│     ├─ dominio/
│     │  ├─ modelos.py             # dataclasses y tipos
│     │  ├─ reglas.py              # reglas puras
│     │  └─ puertos.py             # Protocolos que implementa infraestructura
│     ├─ adaptadores/
│     │  ├─ estado_sqlite.py       # claves de ejecución, bloqueo y resultados
│     │  ├─ fuente_datos.py        # API, fichero o base de datos de entrada
│     │  └─ alertas.py             # aviso de fallo
│     └─ comun/                    # utilidades puras sin dominio
├─ migraciones/
│  └─ 0001-inicial.sql             # una migración por cambio
├─ pruebas/
│  ├─ unidad/
│  ├─ integracion/
│  └─ apoyo/
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  └─ adr/                         # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/     # copia de referencia; no se aplica
```

### Variante en servidor

Si la tarea se ejecuta con cron o systemd en un servidor, se mantiene el mismo árbol y se sustituye `.github/workflows/tarea.yml` por la unidad de systemd o la línea de cron. El contrato de ejecución única y código de salida no cambia.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/paquete/adaptadores/x.py` = 4) |
| Profundidad en `pruebas/` | 5 niveles, para replicar la estructura |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `__main__.py` | 120 líneas; configuración, ejecución y salida |
| `tarea.py` | 250 líneas; orquestación, no reglas |
| `adaptadores/<sistema>.py` | 250 líneas; un sistema por módulo |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/<paquete>/__main__.py` | Configuración, migraciones, ejecución y código de salida | Reglas de negocio |
| `src/<paquete>/tarea.py` | Orquestación del trabajo y manejo de errores | Detalles de HTTP o SQL |
| `src/<paquete>/dominio/` | Modelos, reglas y puertos; Python puro | Red, SQLite, variables de entorno |
| `src/<paquete>/adaptadores/` | Entrada de datos, estado y alertas | Lógica de negocio |
| `src/<paquete>/comun/` | Funciones puras: fechas, formato, claves | Reglas de negocio |
| `migraciones/` | SQL versionado por `PRAGMA user_version` | Datos de prueba |
| `pruebas/unidad/` | Dominio y tarea con dobles | Red real |
| `pruebas/integracion/` | SQLite temporal, migraciones y reloj fijo | Lógica duplicada |
| `pruebas/apoyo/` | Constructores, reloj fijo y fixtures | Código de producción |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |

## Dirección de dependencias

- `comun/` no importa de ninguna otra carpeta del proyecto.
- `dominio/` importa de `comun/` y de la biblioteca estándar; nunca de `tarea.py` ni de `adaptadores/`.
- `tarea.py` importa de `dominio/` y de los adaptadores; no conoce el workflow ni el cron.
- `adaptadores/` implementan los puertos; no importan `tarea.py`.
- `__main__.py` compone configuración, migraciones y tarea; es el único que llama a `sys.exit`.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de una ejecución programada

- **Una ejecución, un proceso:** la tarea no se queda escuchando ni programa trabajos dentro de sí misma. El scheduler la lanza.
- **Idempotencia:** cada ejecución tiene una clave (`AAAA-MM-DD`, periodo o identificador de lote). Si la clave ya está hecha, la tarea termina con `0` sin repetir efectos.
- **Bloqueo:** antes de trabajar se adquiere un bloqueo en SQLite; si otra instancia lo tiene, se sale con `75` (reintentar más tarde), no se duplica el trabajo.
- **Códigos de salida:** `0` éxito, `1` fallo definitivo, `2` configuración inválida, `75` fallo temporal reintentable.
- **Reintentos:** máximo 3, con espera exponencial y solo para errores temporales; nunca para validación.
- **Reloj:** el tiempo se inyecta; la zona de la programación es UTC. Los cálculos de fecha usan `datetime` con `UTC`, no la hora local.
- **Sin interacción:** la tarea no pregunta nada; todo lo necesario viene de configuración o argumentos.
- **Cierre limpio:** se cierran conexiones y se libera el bloqueo en `finally`, incluso si falla.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por una carpeta con nombre de dominio (`dominio/facturacion/`) o por un módulo con nombre de acción (`formatear_fecha.py`).

`comun/` es la única excepción y tiene límites: solo funciones puras, cada módulo nombrado por lo que hace y como máximo cinco ficheros. Si crece, se convierte en dominio.

## Ejemplo

Correcto:

```text
src/mi_tarea/
├─ __main__.py
├─ tarea.py
├─ dominio/reglas.py
└─ adaptadores/
   ├─ estado_sqlite.py
   └─ alertas.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/mi_tarea/dominio/sqlite.py` | Persistencia dentro del dominio |
| `src/mi_tarea/tarea.py` con `sys.exit` | Solo `__main__` decide la salida |
| `src/mi_tarea/__main__.py` con reglas | El arranque no contiene negocio |
| `src/mi_tarea/adaptadores/alertas.py` con lógica de negocio | El adaptador solo envía |
| `migraciones/` con dos cambios en un fichero | Una migración por cambio |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] `__main__.py` no supera 120 líneas y solo él llama a `sys.exit`.
- [ ] La tarea es de ejecución única, idempotente y con bloqueo.
- [ ] Cada cambio de esquema tiene su migración.

# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

Un pipeline tiene cuatro piezas separadas: la **extracción** que lee la fuente, la **transformación** que limpia y conforma, la **carga** que escribe en el almacén y el **dominio** que declara contratos y reglas de calidad. `pipeline.py` orquesta; `__main__.py` arranca una ejecución y sale con un código. La orquestación (cron, Airflow, Dagster) es externa.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ pyproject.toml
├─ uv.lock
├─ .env.example                    # nombres y valores inocuos, sin secretos
├─ config/
│  └─ pipeline.toml                # fuentes, destinos y ventanas
├─ sql/
│  ├─ extraccion/                  # consultas de origen
│  ├─ transformacion/              # consultas DuckDB
│  └─ calidad/                     # comprobaciones SQL
├─ src/
│  └─ <paquete>/
│     ├─ __init__.py
│     ├─ __main__.py               # una ejecución y código de salida
│     ├─ configuracion.py          # entorno y TOML validados
│     ├─ pipeline.py               # orquesta extraer -> transformar -> cargar
│     ├─ extraccion/               # API, CSV, base de datos
│     ├─ transformacion/           # pandas y DuckDB
│     ├─ carga/                    # Parquet y almacén
│     ├─ dominio/
│     │  ├─ modelos.py             # dataclasses y tipos
│     │  ├─ contratos.py           # esquema esperado por tabla
│     │  └─ calidad.py             # comprobaciones y cuarentena
│     └─ comun/                    # utilidades puras sin dominio
├─ datos/                          # salida local; ignorada por git
│  ├─ bronce/                      # crudo, inmutable
│  ├─ plata/                       # limpio y conformado
│  └─ oro/                         # modelado para consulta
├─ pruebas/
│  ├─ unidad/
│  ├─ integracion/
│  └─ datos/                       # fixtures pequeños y sintéticos
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  └─ adr/                         # decisiones: 0001-titulo.md
└─ sistema-visual-normalizado/     # copia de referencia; no se aplica
```

`datos/` no se versiona; solo se versionan los fixtures pequeños de `pruebas/datos/`.

### Variante sin medallón

Si el proyecto solo tiene una tabla de salida, se mantiene `extraccion/`, `transformacion/`, `carga/` y `dominio/`; se eliminan `datos/bronce` y `datos/plata` y se escribe directamente en `datos/oro`. La idempotencia y los contratos no cambian.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` | 4 niveles (`src/paquete/extraccion/api.py` = 3) |
| Profundidad en `pruebas/` | 4 niveles |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `pipeline.py` | 250 líneas; orquesta, no transforma |
| `__main__.py` | 120 líneas; configuración, ejecución y salida |
| Adaptador | 250 líneas; un sistema por módulo |
| Función | 40 líneas |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/<paquete>/pipeline.py` | Orquestación de las tres fases | Reglas de negocio |
| `src/<paquete>/extraccion/` | Lectura de API, CSV, base de datos | Transformación |
| `src/<paquete>/transformacion/` | Limpieza, tipado, joins y agregaciones | Escritura al almacén |
| `src/<paquete>/carga/` | Parquet, DuckDB y almacén | Reglas de calidad |
| `src/<paquete>/dominio/` | Contratos, modelos y calidad; Python puro | pandas, DuckDB, red |
| `src/<paquete>/comun/` | Fechas, claves, particiones | Reglas de negocio |
| `sql/` | Consultas versionadas de cada fase | Datos |
| `config/` | Configuración de fuentes y ventanas | Secretos |
| `datos/` | Salida local (bronce, plata, oro) | Código |
| `pruebas/datos/` | CSV/Parquet pequeños y sintéticos | Datos reales |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |

## Dirección de dependencias

- `comun/` no importa de ninguna otra carpeta del proyecto.
- `dominio/` importa de `comun/` y de la biblioteca estándar; no importa pandas, DuckDB ni adaptadores.
- `transformacion/` importa de `dominio/` y `comun/`; no escribe en el almacén.
- `extraccion/` y `carga/` implementan puertos; no contienen reglas.
- `pipeline.py` compone las tres fases y maneja errores.
- `__main__.py` lee configuración, llama a `pipeline.py` y traduce el resultado a código de salida.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de datos

- **Bronce inmutable:** lo extraído se guarda tal cual, con metadatos de origen y lote; no se corrige a mano.
- **Plata conformada:** tipos, nombres y claves normalizados; una fila por entidad y fecha.
- **Oro consultable:** tablas agregadas o modeladas para preguntas concretas; se puede reconstruir desde plata.
- **Particiones por fecha:** `anio=AAAA/mes=MM/dia=DD` o la unidad que corresponda; una ejecución escribe su partición y no toca las demás.
- **Idempotencia:** reejecutar la misma ventana sobrescribe la partición, no duplica filas.
- **Metadatos:** `_origen`, `_lote`, `_cargado_en` en las tablas; `_calidad` con el resultado de las comprobaciones.
- **Cuarentena:** las filas que fallan el contrato van a `cuarentena/` con el motivo; no se descartan en silencio.
- **Linaje:** cada ejecución registra fuente, ventana, recuento de filas y checks; se puede responder «de dónde salió esta fila».

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por `comun/` con un módulo por responsabilidad o por una fase con nombre.

`comun/` es la única excepción y tiene límites: solo funciones puras, cada módulo nombrado por lo que hace y como máximo cinco ficheros. Si crece, se convierte en dominio.

## Ejemplo

Correcto:

```text
src/mi_etl/
├─ pipeline.py
├─ extraccion/api_pedidos.py
├─ transformacion/limpiar_pedidos.py
├─ carga/parquet_pedidos.py
└─ dominio/contratos.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/mi_etl/pipeline.py` con `read_csv` y `to_parquet` | La orquestación no transforma |
| `src/mi_etl/dominio/transformar.py` importando pandas | El dominio no conoce pandas |
| `datos/` con datos reales versionados | Los datos no se commitean |
| `src/mi_etl/carga/parquet.py` con reglas de calidad | La carga no valida |
| `sql/` con una consulta que borra la tabla | Las acciones destructivas van con guarda |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] `pipeline.py` orquesta y no transforma; el dominio no conoce pandas ni DuckDB.
- [ ] Las particiones son idempotentes y los metadatos están presentes.
- [ ] `datos/` está ignorado y solo se versionan fixtures sintéticos.

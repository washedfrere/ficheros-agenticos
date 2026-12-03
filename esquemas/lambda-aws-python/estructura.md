# Estructura

Qué decide: dónde vive cada artefacto y hasta dónde se puede anidar. Es el primer documento que se aplica: la estructura se crea antes que el código y no se improvisa después.

## Principio

El árbol cuenta la arquitectura antes de abrir un fichero. Una función Lambda tiene tres piezas separadas: el **handler** que recibe el evento, el **dominio** que decide y los **adaptadores** que hablan con AWS. La infraestructura vive en su propia carpeta y no se mezcla con el runtime.

Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

```text
raiz/
├─ README.md ... entrega.md        # marco (no se edita por proyecto)
├─ pyproject.toml
├─ uv.lock
├─ cdk.json
├─ .env.example                    # nombres y valores inocuos, sin secretos
├─ src/
│  ├─ funciones/
│  │  └─ procesar_pedido/          # una carpeta por función Lambda
│  │     ├─ handler.py             # entrada: evento -> caso de uso -> respuesta
│  │     ├─ casos_uso.py           # orquestación de la función
│  │     ├─ modelos.py             # modelos de entrada y salida
│  │     └─ adaptadores/           # DynamoDB, S3, colas, APIs
│  ├─ dominio/
│  │  └─ pedidos/
│  │     ├─ modelos.py             # dataclasses y tipos
│  │     └─ reglas.py              # reglas puras
│  └─ comun/                       # utilidades puras sin dominio
├─ infra/
│  ├─ app.py                       # entrada de CDK
│  ├─ stacks/                      # un stack por entorno o dominio
│  └─ constructos/                 # constructos reutilizables
├─ pruebas/
│  ├─ unidad/
│  ├─ integracion/
│  └─ apoyo/
│     └─ eventos/                  # eventos de ejemplo de Lambda y AWS
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  ├─ adr/                         # decisiones: 0001-titulo.md
│  └─ incidentes/                  # seguridad: AAAA-MM-DD-titulo.md
└─ sistema-visual-normalizado/     # copia de referencia; no se aplica
```

### Variante de una sola función

Si el repositorio contiene una única Lambda, se mantiene la misma separación dentro de `src/funciones/<nombre>/` y `src/dominio/`; no se crean capas vacías. La carpeta `src/comun/` solo aparece cuando hay algo realmente compartido.

## Límites

| Regla | Límite |
|---|---|
| Profundidad en `src/` e `infra/` | 4 niveles (`src/funciones/procesar_pedido/adaptadores/x.py` = 4) |
| Profundidad en `pruebas/` | 5 niveles, para replicar la estructura |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| `handler.py` | 80 líneas; solo entrada, salida y traducción de errores |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/funciones/<nombre>/` | Handler, caso de uso, modelos de entrada y salida y adaptadores de esa función | Reglas de dominio reutilizables |
| `src/dominio/` | Modelos, reglas y puertos; Python puro | `boto3`, red, variables de entorno |
| `src/comun/` | Funciones puras sin dominio: fechas, serialización, validación genérica | Reglas de negocio, AWS |
| `infra/` | CDK: stacks, constructos, permisos y configuración | Código de runtime |
| `pruebas/unidad/` | Pruebas de dominio, handler y adaptadores con dobles | Pruebas contra AWS real |
| `pruebas/integracion/` | Pruebas con `moto` o servicios simulados | Lógica duplicada |
| `pruebas/apoyo/` | Constructores, eventos y fixtures | Código de producción |
| `scripts/` | Automatización puntual o de desarrollo | Lógica de la función |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación generada |
| `docs/incidentes/` | Incidentes de seguridad con causa y alcance | Registro rutinario |

## Dirección de dependencias

- `comun/` no importa de ninguna otra carpeta del proyecto.
- `dominio/` importa de `comun/` y de la biblioteca estándar; nunca de `funciones/`, `adaptadores/` ni `infra/`.
- `funciones/` importa de `dominio/`, `comun/` y sus propios adaptadores.
- `infra/` no importa código de `src/`; referencia el handler por ruta y configura permisos y variables.
- `pruebas/` puede importar de todo.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Reglas específicas de Lambda

- **Handler fino:** `handler.py` valida la entrada, llama al caso de uso y traduce el resultado o el error a la respuesta de Lambda. No contiene reglas de negocio ni llamadas directas a AWS más allá de lo imprescindible.
- **Clientes en el ámbito del módulo:** los clientes de `boto3` se crean una vez, fuera del handler, para reutilizar conexiones en invocaciones calientes.
- **Sin llamadas de red al importar:** el módulo no consulta Secrets Manager, DynamoDB ni APIs durante la carga. Solo se preparan clientes y configuración.
- **Cargas pesadas, diferidas:** una dependencia que no se usa en todos los caminos se importa dentro de la función que la necesita, con un comentario que explique por qué.
- **Configuración al arrancar:** las variables de entorno obligatorias se leen y validan al cargar el módulo; si falta una, la invocación falla con un error claro.
- **Timeout y memoria en CDK**, no en el código. Los valores se declaran en el stack y se justifican en el ADR si se salen de la norma.

## Carpetas prohibidas

`utils/`, `helpers/`, `common/`, `lib/`, `misc/`, `temp/`, `old/`, `backup/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por una carpeta con nombre de dominio (`dominio/pedidos/`) o por un módulo con nombre de acción (`formatear_fecha.py`).

`comun/` es la única excepción y tiene límites: solo funciones puras, cada módulo nombrado por lo que hace y como máximo cinco ficheros. Si crece, se convierte en dominio.

## Ejemplo

Correcto:

```text
src/funciones/procesar_pedido/
├─ handler.py
├─ casos_uso.py
└─ adaptadores/
   ├─ pedidos_dynamodb.py
   └─ cola_sqs.py
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.py` | Cajón de sastre |
| `src/handler.py` | Handler fuera de la carpeta de su función |
| `src/funciones/procesar_pedido/handler.py` con 300 líneas | El handler no es fino |
| `src/dominio/pedidos/repositorio_dynamodb.py` | `boto3` dentro del dominio |
| `infra/app.py` importando `src.funciones` | La infraestructura no importa runtime |
| `src/funciones/procesar-pedido/` | Guion en un paquete Python |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad y número de carpetas y ficheros dentro de los límites.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.
- [ ] El handler no supera 80 líneas y no contiene reglas de negocio.

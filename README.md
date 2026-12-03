# Ficheros Agénticos

[![Documentación](https://github.com/washedfrere/ficheros-agenticos/actions/workflows/docs.yml/badge.svg)](https://github.com/washedfrere/ficheros-agenticos/actions/workflows/docs.yml)

Catálogo de esquemas documentales para que cualquier agente de IA —Cursor, Copilot, Claude Code, Aider o un script propio— genere código con un estilo predecible. Cada esquema es una base completa y autocontenida para un tipo de proyecto: se copia su contenido en la raíz del proyecto y se aplica el estándar.

No es un *scaffolder*: no genera código ni configuraciones. Fija estructura, nombres, comentarios, formato, dependencias, pruebas y entrega. El andamiaje depende de cada proyecto.

## Esquemas publicados

| Esquema | Tipo | Stack | Documentos | Visual |
|---|---|---|---|---|
| [web-pwa-ts](esquemas/web-pwa-ts/README.md) | Web y PWA | TypeScript · Vite · Vitest | 10 | Olivar |
| [lambda-aws-python](esquemas/lambda-aws-python/README.md) | Lambda AWS | Python · CDK · pytest | 10 | Referencia (sin UI) |
| [cli-python](esquemas/cli-python/README.md) | CLI | Python · argparse · hatchling | 10 | Referencia (sin UI) |
| [escritorio-tkinter-python](esquemas/escritorio-tkinter-python/README.md) | Escritorio | Python · Tkinter · ttk | 10 | Olivar Tkinter (ttk + Abel) |
| [api-http-python](esquemas/api-http-python/README.md) | API HTTP | Python · FastAPI · PostgreSQL | 10 | Referencia (sin UI) |
| [bot-telegram-python](esquemas/bot-telegram-python/README.md) | Bot | Python · PTB · SQLite | 10 | Referencia (sin UI) |
| [tarea-programada-python](esquemas/tarea-programada-python/README.md) | Tarea programada | Python · cron · SQLite | 10 | Referencia (sin UI) |
| [sitio-contenido-ts](esquemas/sitio-contenido-ts/README.md) | Sitio de contenido | TypeScript · Astro | 10 | Olivar |
| [libreria-python](esquemas/libreria-python/README.md) | Librería | Python · hatchling · PyPI | 10 | Referencia (sin UI) |
| [extension-navegador-ts](esquemas/extension-navegador-ts/README.md) | Extensión | TypeScript · WXT · MV3 | 10 | Olivar |
| [etl-datos-python](esquemas/etl-datos-python/README.md) | Datos/ETL | Python · pandas · DuckDB | 10 | Referencia (sin UI) |
| [servidor-mcp-python](esquemas/servidor-mcp-python/README.md) | Servidor MCP | Python · MCP · FastMCP | 10 | Referencia (sin UI) |
| [iac-aws](esquemas/iac-aws/README.md) | Infraestructura AWS | Python · CDK v2 | 10 | Referencia (sin UI) |

Los 13 esquemas están publicados.

## Cómo funciona

- Cada esquema incluye su propio README, sus documentos aplicables y una **copia completa del sistema visual**. No depende del repositorio general para funcionar.
- Se copia el contenido de `esquemas/<nombre>/` en la raíz del proyecto. El README del esquema es la entrada que el agente lee primero.
- La redundancia es deliberada: cada esquema se usa por separado. La coherencia se mantiene por revisión, no compartiendo ficheros.
- El root conserva la copia inicial de `sistema-visual-normalizado/` como referencia general.
- El repositorio se versiona globalmente; los esquemas no llevan versión propia.
- Un workflow global valida Markdown y enlaces. No hay CI por esquema.

## Sistema visual

El tema estándar del catálogo es **Olivar**. La copia inicial vive en [`sistema-visual-normalizado/`](sistema-visual-normalizado/) y su documento en [`sistema-visual.md`](sistema-visual-normalizado/sistema-visual.md). Cada esquema lleva su propia copia y no se edita desde los proyectos.

## Estándar común

Todos los esquemas comparten los mismos **15 puntos de aceptación** de intención: estructura, tamaño de ficheros y funciones, cabeceras, nombres, imports, tokens visuales, dependencias, secretos, datos personales, pruebas, comandos y entrega.

Cada esquema adapta los comandos y las referencias a su stack, pero no relaja los puntos. El orden de precedencia es común: README, seguridad, estructura, modularidad, nomenclatura, comentarios, apariencia, dependencias, testing y entrega.

> Regla de oro: una regla que no se puede comprobar en una revisión no es una regla.

## Desviaciones

Las diferencias entre esquemas se resumen aquí; no se documentan regla por regla.

| Esquema | Desviación | Motivo |
|---|---|---|
| web-pwa-ts | Sin desviaciones | Es el esquema de referencia |
| lambda-aws-python | Sin UI: los puntos visuales se marcan `N/A`; comandos Python con `uv`; infraestructura CDK Python | El caso de uso no tiene interfaz |
| cli-python | Sin UI: puntos visuales `N/A`; contrato `stdout`/`stderr` y códigos `0`/`1`/`2`/`130` | El caso de uso no tiene interfaz |
| escritorio-tkinter-python | Interfaz de escritorio: Olivar se aplica con `ttk` y Abel TTF, no con CSS | Tkinter no usa CSS |
| api-http-python | Sin UI: puntos visuales `N/A`; API versionada, problem+json y PostgreSQL | El caso de uso no tiene interfaz |
| bot-telegram-python | Sin UI: puntos visuales `N/A`; idempotencia de `update_id` y SQLite | La interfaz es el chat de Telegram |
| tarea-programada-python | Sin UI: puntos visuales `N/A`; idempotencia, bloqueo y workflow programado | No hay interfaz ni servidor permanente |
| sitio-contenido-ts | Carpetas de Astro en inglés (`pages`, `layouts`); contenido validado y SEO | Nombres impuestos por el framework |
| libreria-python | Sin UI: puntos visuales `N/A`; API pública con semver y matriz 3.11–3.13 | No hay interfaz |
| extension-navegador-ts | Entrypoints de WXT en inglés; permisos mínimos y Shadow DOM para contenido ajeno | Nombres de plataforma y aislamiento del navegador |
| etl-datos-python | Sin UI: puntos visuales `N/A`; contratos, idempotencia y linaje | No hay interfaz |
| servidor-mcp-python | Sin UI: puntos visuales `N/A`; `stdout` reservado al protocolo y tools tipadas | No hay interfaz |
| iac-aws | Sin UI: puntos visuales `N/A`; CDK Python con CLI Node, entornos y `cdk diff` | No hay interfaz |

Los esquemas 01, 02, 04, 05, 06, 08, 10, 11 y 12 no tienen interfaz: marcan `N/A` los puntos visuales y llevan la copia de Olivar como referencia. El 03 aplica Olivar con un binding `ttk` y Abel en TTF; el 07 y el 09 lo aplican con CSS. Estas son las excepciones notables del catálogo.

## Usar un esquema

Copia el contenido en un proyecto nuevo:

```bash
cp -R esquemas/web-pwa-ts/. ../proyecto/
```

En PowerShell:

```powershell
Copy-Item .\esquemas\web-pwa-ts\* ..\proyecto\ -Recurse -Force
```

Crea antes la carpeta de destino. Si el proyecto ya existe, **el comando sobrescribe** `README.md` y cualquier documento con el mismo nombre: copia solo lo que falte y fusiona el índice al principio.

## Estructura del repositorio

```text
.
├─ README.md                      # este catálogo
├─ TODO.md                        # plan y estado de los 13 esquemas
├─ LICENSE
├─ .github/
│  ├─ scripts/check-links.mjs
│  └─ workflows/docs.yml
├─ .markdownlint-cli2.jsonc
├─ esquemas/
│  ├─ web-pwa-ts/                 # esquema publicado
│  ├─ lambda-aws-python/          # esquema publicado
│  ├─ cli-python/                 # esquema publicado
│  ├─ escritorio-tkinter-python/  # esquema publicado
│  ├─ api-http-python/            # esquema publicado
│  ├─ bot-telegram-python/        # esquema publicado
│  ├─ tarea-programada-python/    # esquema publicado
│  ├─ sitio-contenido-ts/         # esquema publicado
│  ├─ libreria-python/            # esquema publicado
│  ├─ extension-navegador-ts/     # esquema publicado
│  ├─ etl-datos-python/           # esquema publicado
│  ├─ servidor-mcp-python/        # esquema publicado
│  └─ iac-aws/                    # esquema publicado
└─ sistema-visual-normalizado/    # copia inicial de Olivar
```

## Mantenimiento

- Un cambio de regla entra por *pull request* en este repositorio, con el ejemplo que lo justifica.
- Los esquemas se actualizan aquí; los proyectos no mantienen variantes locales.
- Al publicar un esquema, se añade a la tabla de publicados y se marca en [TODO.md](TODO.md).
- El CI global debe pasar antes de fusionar.

## Licencia

MIT. Ver [LICENSE](LICENSE).

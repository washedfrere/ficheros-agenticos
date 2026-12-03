# Ficheros Agénticos

Marco de trabajo en Markdown para que cualquier agente de IA —Cursor, Copilot, Claude Code, Aider o un script propio— genere código con un estilo predecible. No depende de ninguna herramienta: son ficheros de texto versionados junto al código, revisables en un *pull request* y legibles por personas.

Este repositorio es la **plantilla**. Mantiene seis documentos base y cuatro ampliaciones: cada proyecto copia los seis base y solo las ampliaciones que necesite.

**El mínimo son seis ficheros.** Cubren las decisiones que un agente toma en cada tarea: dónde poner el código, cuánto partir, cómo nombrar, cómo documentar y cómo escribir. Las ampliaciones cubren riesgos concretos —datos sensibles, terceros, pruebas o informe uniforme— y no se copian por anticipación. Un proyecto con los diez está en el límite razonable de contexto; a partir de ahí, cada fichero extra diluye la atención.

## Cómo se usa

1. Copia los seis ficheros base en la raíz del proyecto (ver [Copiar el marco](#copiar-el-marco)).
2. Copia las ampliaciones que apliquen y elimina del README las filas y puntos que no uses.
3. Rellena el bloque [Perfil del proyecto](#perfil-del-proyecto) con el stack real.
4. Pide al agente que lea **este README primero** y después solo el fichero que corresponda a la tarea.
5. Al terminar, el agente recorre la [lista de aceptación](#lista-de-aceptación) y redacta el [informe de entrega](#informe-de-entrega).

> Regla de oro: una regla que no se puede comprobar en una revisión no es una regla. Se reescribe con un número, un ejemplo o se elimina.

## Orden de precedencia

Si dos reglas entran en conflicto, gana la de menor número. El orden no es jerarquía de importancia, sino de resolución: primero el alcance, después los límites duros de seguridad, luego *dónde* vive cada cosa, *cómo* se parte, *cómo* se llama, *cómo* se documenta y, por último, *cómo* se escribe.

| # | Fichero | Decide | Se lee cuando |
|---|---|---|---|
| 1 | `README.md` | Alcance, precedencia y aceptación | Siempre, antes de tocar código |
| 2 | [`seguridad.md`](seguridad.md) | Clasificación, minimización, retención y secretos; prevalece sobre las reglas técnicas | Hay datos personales, credenciales o pagos |
| 3 | [`estructura.md`](estructura.md) | Dónde va cada artefacto y cuánto se anida | Se crea el proyecto, se añade una carpeta |
| 4 | [`modularidad.md`](modularidad.md) | Tamaño de ficheros y funciones; cuándo dividir | Se añade o se parte un fichero |
| 5 | [`nomenclatura.md`](nomenclatura.md) | Nombres de ficheros, variables, tipos y tests | Se nombra cualquier cosa |
| 6 | [`comentarios.md`](comentarios.md) | Cabeceras, docstrings y comentarios | Se escribe documentación en el código |
| 7 | [`apariencia.md`](apariencia.md) | Formato, imports, errores, registro, CSS | Se escribe el código y se formatea |
| 8 | [`dependencias.md`](dependencias.md) | Librerías permitidas, altas, configuración y secretos | Se añade una dependencia o una variable de entorno |
| 9 | [`testing.md`](testing.md) | Qué se prueba, estructura y cobertura | Se escribe o se revisa una prueba |
| 10 | [`entrega.md`](entrega.md) | Qué se reporta y cómo se autoverifica | Al terminar cualquier tarea |

`seguridad.md` es la única ampliación que se adelanta: si existe, prevalece sobre las reglas de los ficheros 3 a 10. Si no se copia, su fila se ignora y el resto se lee en orden.

## Perfil del proyecto

Único bloque que se edita al copiar el marco. Si el proyecto cambia de stack, se actualiza aquí y en la sección «Perfil del stack» de `apariencia.md`; el resto de reglas se mantiene.

```markdown
- Stack: TypeScript 5 · Vite · PWA
- Entorno: navegador (Chromium, Firefox, Safari)
- Pruebas: Vitest
- Formato: Prettier + ESLint
- Tema visual: Olivar (`sistema-visual-normalizado/`)
- Idioma de identificadores y comentarios: español
- Idioma de la documentación: español
- Repositorio plantilla: https://github.com/washedfrere/ficheros-agenticos
```

## Repositorio

```
ficheros-agenticos/
├─ README.md                      # este fichero
├─ estructura.md
├─ modularidad.md
├─ nomenclatura.md
├─ comentarios.md
├─ apariencia.md
├─ seguridad.md                   # ampliación: datos sensibles
├─ dependencias.md                # ampliación: terceros y secretos
├─ testing.md                     # ampliación: pruebas
├─ entrega.md                     # ampliación: informe final
├─ sistema-visual-normalizado/    # tema Olivar; no se edita desde los proyectos
│  ├─ SKILL.md
│  ├─ tokens.css
│  ├─ fuentes.css
│  ├─ fonts/
│  └─ licencias/
└─ LICENSE
```

## Sistema visual

`sistema-visual-normalizado/` contiene **Olivar**, el tema estándar de este repositorio: tokens CSS, tipografía **Abel** autoalojada, recetas de componentes, reglas de accesibilidad y metadatos PWA. Se lee antes de escribir cualquier vista; el detalle está en [`SKILL.md`](sistema-visual-normalizado/SKILL.md).

Reglas que el agente no puede saltarse:

- Los componentes se construyen **solo con tokens de Olivar**; ningún color hexadecimal, `rgb()` ni nombre de color fuera de `:root`.
- Si hace falta un tono nuevo, se deriva con `color-mix()` sobre un token existente o se documenta como extensión del tema.
- Tipografía Abel autoalojada, sin CDN ni `@import`; se carga `fuentes.css` antes que los estilos de componentes.
- Objetivos táctiles de 44 px, foco visible y contraste mínimo de 4,5:1.
- La carpeta se copia tal cual. Los cambios visuales se hacen en este repositorio, no en cada proyecto.

Si el proyecto no tiene interfaz, esta sección no aplica y la carpeta no se copia.

## Lista de aceptación

El agente recorre esta lista antes de dar una tarea por terminada. Si un punto no aplica, se marca `N/A` con el motivo; no se borra.

- [ ] Existen los ficheros aplicables del marco y solo se han editado los perfiles.
- [ ] Toda carpeta nueva está prevista en `estructura.md` y respeta la dirección de dependencias.
- [ ] Ningún fichero supera 250 líneas (400 con excepción) ni ninguna función 40.
- [ ] Anidamiento máximo de 3 niveles y 4 parámetros por función.
- [ ] Cada fichero fuente tiene la cabecera de cuatro campos de `comentarios.md`.
- [ ] Los nombres cumplen `nomenclatura.md`, sin abreviaturas fuera de la lista permitida.
- [ ] No hay `any`, `@ts-ignore`, `console.log` fuera del registro ni código comentado.
- [ ] Los imports están agrupados y ordenados, sin comodines.
- [ ] La interfaz usa solo tokens de Olivar; ningún color literal fuera de `:root`.
- [ ] Toda dependencia nueva está justificada en `dependencias.md`, con licencia y auditoría.
- [ ] No hay secretos en el código ni en el historial, y `.env.example` no contiene valores.
- [ ] Los datos personales se minimizan, no aparecen en URL ni registros y tienen retención definida.
- [ ] Las pruebas cubren reglas, errores y regresiones, y el umbral de cobertura se cumple.
- [ ] Pasan `pnpm lint`, `pnpm test` y `pnpm build` (o sus equivalentes).
- [ ] El informe de entrega está completo y sus comprobaciones coinciden con el estado final.

## Informe de entrega

El formato completo, las reglas y un ejemplo están en [`entrega.md`](entrega.md). En resumen: resultado, cambios, decisiones, comprobaciones, aceptación sobre 15 y pendiente. Se copia en la respuesta final; no se crea un fichero nuevo.

## Ampliaciones

No se copian por anticipación. Se activan cuando el proyecto las necesita.

| Fichero | Se copia cuando | Aporta |
|---|---|---|
| [`seguridad.md`](seguridad.md) | Se recogen datos personales, credenciales o pagos | Clasificación, minimización, retención, ejemplo ligero de datos sensibles |
| [`dependencias.md`](dependencias.md) | Aparece una librería externa o una variable de entorno | Librerías aprobadas, criterio de alta, configuración y secretos |
| [`testing.md`](testing.md) | Aparece el primer test o se repite un bug | Pirámide, cobertura mínima, estructura y nombres de pruebas |
| [`entrega.md`](entrega.md) | Se quiere un informe uniforme al cerrar cada tarea | Plantilla de reporte y autoverificación |

## Copiar el marco

Seis ficheros base:

```bash
cp README.md estructura.md modularidad.md nomenclatura.md comentarios.md apariencia.md ../nuevo-proyecto/
```

Ampliaciones que apliquen (quitar las que no se usen):

```bash
cp seguridad.md dependencias.md testing.md entrega.md ../nuevo-proyecto/
```

Sistema visual, si hay interfaz:

```bash
cp -r sistema-visual-normalizado ../nuevo-proyecto/
```

En PowerShell:

```powershell
Copy-Item README.md,estructura.md,modularidad.md,nomenclatura.md,comentarios.md,apariencia.md ..\nuevo-proyecto\
Copy-Item seguridad.md,dependencias.md,testing.md,entrega.md ..\nuevo-proyecto\   # solo las que apliquen
Copy-Item sistema-visual-normalizado ..\nuevo-proyecto\ -Recurse                 # opcional
```

En un proyecto existente no se sobrescribe su README: se copia el marco con otro nombre o se fusiona el índice al principio. El resto de ficheros no colisiona.

## Mantenimiento

- Una regla nueva entra por *pull request* en este repositorio, con el ejemplo que la justifica.
- Los proyectos sincronizan los ficheros; no mantienen variantes locales.
- Si un proyecto necesita una excepción, se documenta en su README y se propone aquí si es reutilizable.
- Los ejemplos mandan sobre la prosa: ante duda, se copia el ejemplo.

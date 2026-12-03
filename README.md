# Ficheros Agénticos

Marco de trabajo en Markdown para que cualquier agente de IA —Cursor, Copilot, Claude Code, Aider o un script propio— genere código con un estilo predecible. No depende de ninguna herramienta: son ficheros de texto versionados junto al código, revisables en un *pull request* y legibles por personas.

Este repositorio es la **plantilla**. Cada proyecto nuevo copia los seis ficheros, rellena su perfil y no los modifica por su cuenta: las reglas se cambian aquí y se sincronizan.

Seis es el mínimo que cubre las decisiones que un agente toma en cada tarea: dónde poner el código, cuánto partir, cómo nombrar, cómo documentar y cómo escribir. Cada fichero extra consume contexto y diluye la atención; se añade solo cuando se observa un fallo repetido, nunca por anticipación.

## Cómo se usa

1. Copia los seis ficheros en la raíz del proyecto (ver [Copiar el marco](#copiar-el-marco)).
2. Rellena el bloque [Perfil del proyecto](#perfil-del-proyecto) con el stack real.
3. Pide al agente que lea **este README primero** y después solo el fichero que corresponda a la tarea.
4. Al terminar, el agente recorre la [lista de aceptación](#lista-de-aceptación) y redacta el [informe de entrega](#informe-de-entrega).

> Regla de oro: una regla que no se puede comprobar en una revisión no es una regla. Se reescribe con un número, un ejemplo o se elimina.

## Orden de precedencia

Si dos reglas entran en conflicto, gana la de menor número. El orden no es jerarquía de importancia, sino de resolución: primero se decide *dónde* vive algo, luego *cómo* se parte, *cómo* se llama, *cómo* se documenta y, por último, *cómo* se escribe.

| # | Fichero | Decide | Se lee cuando |
|---|---|---|---|
| 1 | `README.md` | Alcance, precedencia y aceptación | Siempre, antes de tocar código |
| 2 | [`estructura.md`](estructura.md) | Dónde va cada artefacto y cuánto se anida | Se crea el proyecto, se añade una carpeta |
| 3 | [`modularidad.md`](modularidad.md) | Tamaño de ficheros y funciones; cuándo dividir | Se añade o se parte un fichero |
| 4 | [`nomenclatura.md`](nomenclatura.md) | Nombres de ficheros, variables, tipos y tests | Se nombra cualquier cosa |
| 5 | [`comentarios.md`](comentarios.md) | Cabeceras, docstrings y comentarios | Se escribe documentación en el código |
| 6 | [`apariencia.md`](apariencia.md) | Formato, imports, errores, registro, CSS | Se escribe el código y se formatea |

Los ficheros opcionales se insertan **después** del fichero que amplían y nunca lo contradicen.

## Perfil del proyecto

Único bloque que se edita al copiar el marco. Si el proyecto cambia de stack, se actualiza aquí y en la sección «Perfil del stack» de `apariencia.md`; el resto de reglas se mantiene.

```markdown
- Stack: TypeScript 5 · Vite · PWA
- Entorno: navegador (Chromium, Firefox, Safari)
- Pruebas: Vitest
- Formato: Prettier + ESLint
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
├─ sistema-visual-normalizado/    # identidad visual; no se edita desde los proyectos
│  ├─ SKILL.md
│  ├─ tokens.css
│  ├─ fuentes.css
│  ├─ fonts/
│  └─ licencias/
└─ LICENSE
```

## Sistema visual

`sistema-visual-normalizado/` es la fuente de verdad de la interfaz. Contiene los tokens CSS, la tipografía autoalojada, las recetas de componentes, las reglas de accesibilidad y los metadatos PWA. Se lee antes de escribir cualquier vista.

Reglas que el agente no puede saltarse:

- Los componentes se construyen **solo con tokens** de `tokens.css`; ningún color hexadecimal, `rgb()` ni nombre de color fuera de `:root`.
- Si hace falta un tono nuevo, se deriva con `color-mix()` sobre un token existente o se documenta como extensión del sistema.
- Tipografía autoalojada, sin CDN ni `@import`; se carga `fuentes.css` antes que los estilos de componentes.
- Objetivos táctiles de 44 px, foco visible y contraste mínimo de 4,5:1.
- La carpeta se copia tal cual. Los cambios visuales se hacen en este repositorio, no en cada proyecto.

Si el proyecto no tiene interfaz, esta sección no aplica y la carpeta no se copia.

## Lista de aceptación

El agente recorre esta lista antes de dar una tarea por terminada. Si un punto no aplica, se marca `N/A` con el motivo; no se borra.

- [ ] Existen los seis ficheros y solo se han editado los perfiles del README y de `apariencia.md`.
- [ ] Toda carpeta nueva está prevista en `estructura.md`.
- [ ] Ningún fichero supera 250 líneas ni ninguna función 40.
- [ ] Anidamiento máximo de 3 niveles y 4 parámetros por función.
- [ ] Cada fichero fuente tiene la cabecera de cuatro campos de `comentarios.md`.
- [ ] Los nombres cumplen `nomenclatura.md` y no hay abreviaturas fuera de la lista permitida.
- [ ] No hay `any`, `@ts-ignore`, `console.log` fuera de desarrollo ni código comentado.
- [ ] Los imports están agrupados y ordenados, sin comodines.
- [ ] La interfaz usa solo tokens del sistema visual; ningún color literal fuera de `:root`.
- [ ] Pasan `pnpm lint`, `pnpm test` y `pnpm build` (o sus equivalentes).
- [ ] No hay secretos en el repositorio y existe `.env.example`.
- [ ] El informe de entrega está completo y las comprobaciones están pegadas.

## Informe de entrega

Plantilla fija para cerrar cada tarea. Se copia en la respuesta final, no en un fichero nuevo.

```markdown
## Entrega

- **Qué se ha hecho:** una frase con el resultado, no con la actividad.
- **Ficheros creados o modificados:** rutas relativas, una por línea.
- **Decisiones y por qué:** solo las que no se deducen del código.
- **Comprobaciones ejecutadas:** comando y resultado (`lint`, `test`, `build`).
- **Pendiente y riesgos:** lo que queda fuera o puede fallar.
- **Aceptación:** X/12 puntos; los `N/A`, con motivo.
```

## Extensiones

No se añaden por anticipación. Se añaden cuando el agente falla de forma sistemática en eso.

| Fichero | Añadir cuando | Contenido |
|---|---|---|
| `dependencias.md` | Aparece la primera librería externa o un secreto | Librerías permitidas, criterio para añadir, configuración y secretos |
| `testing.md` | Aparece el primer test o se repite un bug | Qué se prueba, estructura y nombres de tests, cobertura mínima |
| `entrega.md` | El informe crece y deja de caber en el README | Plantilla de reporte y autoverificación |
| `seguridad.md` | Se manejan datos personales o autenticación | Validación, permisos, secretos, dependencias |

## Copiar el marco

En un proyecto existente no se sobrescribe su README: se copia el marco con otro nombre o se fusiona el índice al principio. El resto de ficheros no colisiona.

```bash
cp README.md estructura.md modularidad.md nomenclatura.md comentarios.md apariencia.md ../nuevo-proyecto/
# opcional, si el proyecto tiene interfaz
cp -r sistema-visual-normalizado ../nuevo-proyecto/
```

En PowerShell:

```powershell
Copy-Item README.md,estructura.md,modularidad.md,nomenclatura.md,comentarios.md,apariencia.md ..\nuevo-proyecto\
Copy-Item sistema-visual-normalizado ..\nuevo-proyecto\ -Recurse   # opcional
```

## Mantenimiento

- Una regla nueva entra por *pull request* en este repositorio, con el ejemplo que la justifica.
- Los proyectos sincronizan los ficheros; no mantienen variantes locales.
- Si un proyecto necesita una excepción, se documenta en su README y se propone aquí si es reutilizable.
- Los ejemplos mandan sobre la prosa: ante duda, se copia el ejemplo.

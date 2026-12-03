# Ficheros Agénticos — Esquema sitio de contenido (TypeScript)

Base documental autocontenida para **sitios de contenido en TypeScript con Astro**: blog, documentación o web de marca con contenido versionado en Markdown/MDX. Define la estructura, el estilo y las convenciones que debe seguir un agente; **no incluye andamiaje ejecutable**: la configuración, las páginas y el contenido los decide cada proyecto. Se copia el contenido de esta carpeta en la raíz del proyecto y se aplica el estándar.

Este esquema forma parte del catálogo [Ficheros Agénticos](https://github.com/washedfrere/ficheros-agenticos). El repositorio se versiona globalmente; el esquema no lleva versión propia.

Este esquema **sí tiene interfaz**: el sitio se publica con Olivar. La copia de `sistema-visual-normalizado/` se aplica con tokens CSS y tipografía Abel.

## Cómo se usa

1. Copia el contenido de esta carpeta en la raíz del proyecto (ver [Copiar el esquema](#copiar-el-esquema)).
2. Rellena el bloque [Perfil del proyecto](#perfil-del-proyecto) con el dominio, el contenido y las integraciones reales.
3. Pide al agente que lea **este README primero** y después solo el documento que corresponda a la tarea.
4. Al terminar, el agente recorre la [lista de aceptación](#lista-de-aceptación) y redacta el [informe de entrega](#informe-de-entrega).

> Regla de oro: una regla que no se puede comprobar en una revisión no es una regla. Se reescribe con un número, un ejemplo o se elimina.

## Alcance

- **Sí:** árbol del proyecto, límites de tamaño, nombres, docstrings, formato, dependencias, contenido, SEO, accesibilidad, pruebas, seguridad, sistema visual y entrega.
- **No:** `package.json`, `pnpm-lock.yaml`, `astro.config.mjs`, páginas, layouts, colecciones, contenido ni dependencias instaladas. Eso depende de cada proyecto.
- El esquema es autocontenido: incluye sus diez documentos y su copia del sistema visual. No necesita leer nada del repositorio general.

## Orden de precedencia

Si dos reglas entran en conflicto, gana la de menor número. El orden no es jerarquía de importancia, sino de resolución: primero el alcance, después los límites duros de seguridad, luego *dónde* vive cada cosa, *cómo* se parte, *cómo* se llama, *cómo* se documenta y, por último, *cómo* se escribe.

| # | Fichero | Decide | Se lee cuando |
|---|---|---|---|
| 1 | `README.md` | Alcance, precedencia y aceptación | Siempre, antes de tocar código |
| 2 | [`seguridad.md`](seguridad.md) | Contenido, formularios, terceros y cabeceras; prevalece sobre las reglas técnicas | Se incrusta contenido externo, se recogen datos o se publica |
| 3 | [`estructura.md`](estructura.md) | Dónde va cada artefacto y cuánto se anida | Se crea el proyecto, se añade una página o una colección |
| 4 | [`modularidad.md`](modularidad.md) | Tamaño de módulos y funciones; cuándo dividir | Se añade o se parte un fichero |
| 5 | [`nomenclatura.md`](nomenclatura.md) | Nombres de ficheros, rutas, componentes y campos | Se nombra cualquier cosa |
| 6 | [`comentarios.md`](comentarios.md) | Cabeceras, docstrings y comentarios | Se escribe documentación en el código |
| 7 | [`apariencia.md`](apariencia.md) | Prettier, imports, errores, Astro, CSS y SEO | Se escribe el código y se formatea |
| 8 | [`dependencias.md`](dependencias.md) | Librerías permitidas, altas, configuración y secretos | Se añade una dependencia o una integración |
| 9 | [`testing.md`](testing.md) | Qué se prueba, estructura y cobertura | Se escribe o se revisa una prueba |
| 10 | [`entrega.md`](entrega.md) | Qué se reporta y cómo se autoverifica | Al terminar cualquier tarea |

`seguridad.md` es la única ampliación que se adelanta: prevalece sobre las reglas de los documentos 3 a 10.

## Perfil del proyecto

Único bloque que se edita al copiar el esquema. Si el proyecto cambia de generador o de stack, se actualiza aquí y en la sección «Perfil del stack» de `apariencia.md`; el resto de reglas se mantiene.

```markdown
- Runtime: Node.js 22 · TypeScript 5
- Generador: Astro 5 (salida estática)
- Gestor de paquetes: pnpm
- Contenido: colecciones Markdown/MDX en `src/content/`
- Pruebas: Vitest + Playwright + axe
- Formato y lint: Prettier + ESLint + `astro check`
- Tema visual: Olivar (`sistema-visual-normalizado/`)
- Idioma del contenido y de los identificadores: español
- Despliegue: hosting estático con cabeceras propias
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
   └─ licencias/
```

## Sistema visual

`sistema-visual-normalizado/` contiene **Olivar**, el tema estándar del esquema: tokens CSS, tipografía **Abel** autoalojada, recetas de componentes, reglas de accesibilidad y metadatos PWA. Se aplica a todas las páginas del sitio.

Reglas que el agente no puede saltarse:

- Los componentes se construyen **solo con tokens de Olivar**; ningún color hexadecimal, `rgb()` ni nombre de color fuera del bloque `:root`.
- Si hace falta un tono nuevo, se deriva con `color-mix()` sobre un token existente o se documenta como extensión del tema.
- Tipografía Abel autoalojada, sin CDN ni `@import`; se carga `fuentes.css` antes que los estilos de página.
- Objetivos táctiles de 44 px, foco visible y contraste mínimo de 4,5:1.
- El contenido se lee en dark-first; no se inventa un tema claro sin decisión explícita.
- La carpeta se copia tal cual. Los cambios visuales se hacen en el repositorio general, no en cada proyecto.

## Lista de aceptación

El agente recorre esta lista antes de dar una tarea por terminada. Si un punto no aplica, se marca `N/A` con el motivo; no se borra.

- [ ] Existen los diez documentos del esquema y solo se han editado los perfiles.
- [ ] Toda carpeta nueva está prevista en `estructura.md` y respeta la dirección de dependencias.
- [ ] Ningún fichero supera 250 líneas (400 con excepción) ni ninguna función 40.
- [ ] Anidamiento máximo de 3 niveles y 4 parámetros por función.
- [ ] Cada fichero fuente tiene la cabecera de cuatro campos de `comentarios.md`.
- [ ] Los nombres cumplen `nomenclatura.md`, sin abreviaturas fuera de la lista permitida.
- [ ] No hay `any`, `@ts-ignore`, `console.log` ni código comentado.
- [ ] Los imports están agrupados y ordenados, sin comodines.
- [ ] La interfaz usa solo tokens de Olivar; ningún color literal fuera de `:root`; Abel autoalojada.
- [ ] Toda dependencia nueva está justificada en `dependencias.md`, con licencia y auditoría.
- [ ] No hay secretos en el código ni en el historial; las variables públicas se documentan.
- [ ] Los formularios y la analítica minimizan datos, avisan y no cargan terceros sin consentimiento.
- [ ] El contenido valida contra su colección, los enlaces no están rotos y las pruebas e2e pasan.
- [ ] Pasan `pnpm check`, `pnpm format:check`, `pnpm test`, `pnpm build` y `pnpm test:e2e`.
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

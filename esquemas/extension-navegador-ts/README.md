# Ficheros Agénticos — Esquema extensión de navegador (TypeScript)

Base documental autocontenida para **extensiones de navegador Manifest V3 en TypeScript** construidas con WXT. Define la estructura, el estilo y las convenciones que debe seguir un agente; **no incluye andamiaje ejecutable**: el código, el manifiesto y la publicación los decide cada proyecto. Se copia el contenido de esta carpeta en la raíz del proyecto y se aplica el estándar.

Este esquema forma parte del catálogo [Ficheros Agénticos](https://github.com/washedfrere/ficheros-agenticos). El repositorio se versiona globalmente; el esquema no lleva versión propia.

Este esquema **sí tiene interfaz**: el popup y las opciones se pintan con Olivar. La copia de `sistema-visual-normalizado/` se aplica con tokens CSS y tipografía Abel; el contenido inyectado en páginas ajenas se aísla con Shadow DOM.

## Cómo se usa

1. Copia el contenido de esta carpeta en la raíz del proyecto (ver [Copiar el esquema](#copiar-el-esquema)).
2. Rellena el bloque [Perfil del proyecto](#perfil-del-proyecto) con el nombre, los permisos y las tiendas reales.
3. Pide al agente que lea **este README primero** y después solo el documento que corresponda a la tarea.
4. Al terminar, el agente recorre la [lista de aceptación](#lista-de-aceptación) y redacta el [informe de entrega](#informe-de-entrega).

> Regla de oro: una regla que no se puede comprobar en una revisión no es una regla. Se reescribe con un número, un ejemplo o se elimina.

## Alcance

- **Sí:** árbol del proyecto, límites de tamaño, nombres, docstrings, formato, dependencias, pruebas, manifiesto, permisos, mensajería, almacenamiento, seguridad, sistema visual y entrega.
- **No:** `package.json`, `pnpm-lock.yaml`, `wxt.config.ts`, entrypoints, manifest generado, iconos ni dependencias instaladas. Eso depende de cada proyecto.
- El esquema es autocontenido: incluye sus diez documentos y su copia del sistema visual. No necesita leer nada del repositorio general.

## Orden de precedencia

Si dos reglas entran en conflicto, gana la de menor número. El orden no es jerarquía de importancia, sino de resolución: primero el alcance, después los límites duros de seguridad, luego *dónde* vive cada cosa, *cómo* se parte, *cómo* se llama, *cómo* se documenta y, por último, *cómo* se escribe.

| # | Fichero | Decide | Se lee cuando |
|---|---|---|---|
| 1 | `README.md` | Alcance, precedencia y aceptación | Siempre, antes de tocar código |
| 2 | [`seguridad.md`](seguridad.md) | Permisos, contenido ajeno, mensajería y datos; prevalece sobre las reglas técnicas | Se pide un permiso, se inyecta contenido o se guarda algo |
| 3 | [`estructura.md`](estructura.md) | Dónde va cada artefacto y cuánto se anida | Se crea el proyecto, se añade un entrypoint o un mensaje |
| 4 | [`modularidad.md`](modularidad.md) | Tamaño de módulos y funciones; cuándo dividir | Se añade o se parte un fichero |
| 5 | [`nomenclatura.md`](nomenclatura.md) | Nombres de entrypoints, mensajes, claves y pruebas | Se nombra cualquier cosa |
| 6 | [`comentarios.md`](comentarios.md) | Cabeceras, docstrings y comentarios | Se escribe documentación en el código |
| 7 | [`apariencia.md`](apariencia.md) | Prettier, imports, errores, WXT, CSS y build | Se escribe el código y se formatea |
| 8 | [`dependencias.md`](dependencias.md) | Librerías permitidas, altas, build y publicación | Se añade una dependencia o se publica |
| 9 | [`testing.md`](testing.md) | Qué se prueba, estructura y cobertura | Se escribe o se revisa una prueba |
| 10 | [`entrega.md`](entrega.md) | Qué se reporta y cómo se autoverifica | Al terminar cualquier tarea |

`seguridad.md` es la única ampliación que se adelanta: prevalece sobre las reglas de los documentos 3 a 10.

## Perfil del proyecto

Único bloque que se edita al copiar el esquema. Si el proyecto cambia de framework o de navegadores objetivo, se actualiza aquí y en la sección «Perfil del stack» de `apariencia.md`; el resto de reglas se mantiene.

```markdown
- Runtime: Node.js 22 · TypeScript 5
- Framework: WXT (Manifest V3)
- Gestor de paquetes: pnpm
- Objetivo: Chrome/Edge MV3; Firefox con el mismo código cuando WXT lo soporte
- Interfaz: popup y opciones con Olivar; contenido inyectado con Shadow DOM
- Pruebas: Vitest + Playwright
- Formato y lint: Prettier + ESLint + `wxt prepare`
- Publicación: Chrome Web Store, Edge Add-ons y Firefox AMO
- Idioma de identificadores, textos y documentación: español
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

`sistema-visual-normalizado/` contiene **Olivar**: tokens CSS, tipografía **Abel** autoalojada, recetas de componentes, accesibilidad y metadatos. Se aplica al popup y a la página de opciones.

Reglas que el agente no puede saltarse:

- Los componentes usan **solo tokens de Olivar**; ningún color hexadecimal, `rgb()` ni nombre de color fuera de `:root`.
- Tipografía Abel autoalojada, sin CDN; se carga `fuentes.css` antes que los estilos del popup.
- El popup y las opciones son páginas propias; el contenido inyectado en una página ajena vive en un **Shadow DOM** con su copia de estilos y no filtra CSS al sitio.
- Objetivos táctiles de 44 px, foco visible y contraste mínimo 4,5:1.
- La carpeta se copia tal cual. Los cambios visuales se hacen en el repositorio general.

## Lista de aceptación

El agente recorre esta lista antes de dar una tarea por terminada. Si un punto no aplica, se marca `N/A` con el motivo; no se borra.

- [ ] Existen los diez documentos del esquema y solo se han editado los perfiles.
- [ ] Toda carpeta nueva está prevista en `estructura.md` y respeta la dirección de dependencias.
- [ ] Ningún módulo supera 250 líneas (400 con excepción) ni ninguna función 40.
- [ ] Anidamiento máximo de 3 niveles y 4 parámetros por función.
- [ ] Cada fichero fuente tiene la cabecera de cuatro campos de `comentarios.md`.
- [ ] Los nombres cumplen `nomenclatura.md`, sin abreviaturas fuera de la lista permitida.
- [ ] No hay `any`, `@ts-ignore`, `console.log` ni código comentado.
- [ ] Los imports están agrupados y ordenados; los auto-imports de WXT se limitan a `define*`, `browser` y `storage`.
- [ ] La interfaz usa solo tokens de Olivar; el contenido inyectado está aislado con Shadow DOM.
- [ ] Toda dependencia nueva está justificada en `dependencias.md`, con licencia y auditoría.
- [ ] No hay secretos en el código ni en el historial; los tokens de tienda viven en CI.
- [ ] Los permisos son mínimos y están justificados; el almacenamiento no guarda datos innecesarios.
- [ ] Las pruebas cubren mensajería, almacenamiento, permisos y el flujo principal; el umbral se cumple.
- [ ] Pasan `pnpm check`, `pnpm lint`, `pnpm test`, `pnpm build`, `pnpm test:e2e` y `pnpm zip`.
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

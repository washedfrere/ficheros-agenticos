# Plan — Sustituir `SKILL.md` por un documento normal

> **Estado:** aplicado en el commit de este cambio; pendiente de revisión y ok del usuario.
>
> **Alcance:** 14 copias del sistema visual (raíz + 13 esquemas), 23 referencias en los README de los esquemas y el README raíz.
>
> **Restricción:** no se toca el contenido visual (tokens, fuentes, componentes, reglas). Solo cambian el nombre del documento, sus metadatos y las referencias. El sistema queda como **sistema-visual-normalizado** y el tema como **Olivar**.

## Contexto

El antiguo `SKILL.md` conservaba el formato de activación de una skill: frontmatter con `name`, `description` y `whenToUse`, y tres frases del cuerpo que hablaban de “skill”. Eso contradice la premisa del repositorio —markdown portable y lectura explícita— y podía hacer que un agente lo tratara como una skill en lugar de como un documento del sistema visual.

La decisión es convertirlo en un documento normal, `sistema-visual.md`, sin metadatos de activación y sin referencias externas al tema Olivar.

## Cambios

### 1. Renombrar las 14 copias

- [x] Renombrar la copia de la raíz: `sistema-visual-normalizado/SKILL.md` → `sistema-visual-normalizado/sistema-visual.md`.
- [x] Renombrar las 13 copias de los esquemas.
- **Revisión adversaria:** 14 ficheros nuevos con el nombre correcto, 0 con el nombre antiguo y ninguna copia duplicada. Git registra los cambios como renombrados.

### 2. Quitar el frontmatter y el nombre de activación

- [x] Eliminar el bloque `---` con `name`, `description` y `whenToUse`.
- [x] Cambiar el título a «Sistema visual normalizado — Olivar».
- **Revisión adversaria:** el documento empieza por un `#`; no quedan `name:`, `description:` ni `whenToUse:`; no queda el título antiguo.

### 3. Eliminar la palabra “skill” del documento

- [x] «Archivos de apoyo del skill» → «Archivos de apoyo del sistema».
- [x] «junto al skill» → «junto a este documento».
- [x] «El skill incluye» → «El sistema incluye».
- **Revisión adversaria:** 0 apariciones de “skill” en las 14 copias de `sistema-visual.md`, y 0 referencias a temas ajenos a Olivar.

### 4. Mantener las copias idénticas

- [x] Copiar el documento limpio de la raíz a los 13 esquemas.
- **Revisión adversaria:** las 14 copias tienen el mismo hash SHA-256. La copia de Tkinter conserva además su carpeta `tkinter/` y su binding.

### 5. Actualizar las referencias

- [x] Reemplazar `SKILL.md` por `sistema-visual.md` en los 23 puntos de los 13 README de los esquemas: árboles y enlaces.
- **Revisión adversaria:** 0 referencias al nombre antiguo en los README; 23 referencias al nuevo; los enlaces resuelven.

### 6. Incluir el sistema visual de la raíz

- [x] Renombrar también la copia inicial de `sistema-visual-normalizado/`.
- [x] Añadir en el README raíz una sección «Sistema visual» que enlaza la carpeta y el documento.
- **Revisión adversaria:** la raíz tiene `sistema-visual.md`, el README raíz lo enlaza y la copia de la raíz sigue siendo la referencia de las 13 copias.

### 7. Confirmar que no hay cambios colaterales

- [x] No se han tocado `tokens.css`, `fuentes.css`, `fonts/`, `licencias/` ni el binding de Tkinter.
- [x] No se han modificado los documentos internos de los esquemas (`estructura.md`, `modularidad.md`, etc.); solo los 13 README para actualizar referencias.
- **Revisión adversaria:** el diff solo contiene los renombrados, los 13 README de esquemas, el README raíz y este plan; no hay cambios en el sistema visual más allá del documento.

## Verificación final

- [x] 14 `sistema-visual.md`, 0 `SKILL.md`.
- [x] 14 hashes idénticos.
- [x] 0 apariciones de “skill” en el documento del sistema visual.
- [x] 0 referencias al nombre antiguo en los README de los esquemas.
- [x] 23 referencias nuevas en los README; 158 enlaces locales sin rotos.
- [x] 132 ficheros Markdown con 0 incidencias de lint.
- [x] `git diff --check` sin errores.
- [ ] Revisión del usuario y ok al cambio.

## Decisiones

- **Nombre `sistema-visual.md`**, no `README.md`, para no confundirlo con el README del esquema que lo contiene.
- **Sin adaptador de skill.** Si en el futuro hace falta cargarlo como skill, se creará fuera de los esquemas, para que las copias sigan siendo documentos normales.
- **Solo Olivar.** No se añaden referencias a otros sistemas visuales; el tema del repositorio es Olivar.

## Pendiente

- Revisión del cambio por el usuario. Si hay ajustes, se harán en un commit posterior a este.

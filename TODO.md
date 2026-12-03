# TODO — Catálogo de esquemas

> **Estado:** planificación. No se implementa ningún esquema hasta que este documento esté aprobado.
>
> **Modelo:** cada esquema es una base documental completa y autocontenida: README, documentos aplicables y copia del sistema visual. No incluye andamiaje ejecutable, `LICENSE`, pruebas ejecutables ni CI propia. Se copia su carpeta al root de un proyecto y el estándar se aplica allí. La redundancia es deliberada; la coherencia se mantiene por revisión, no por herencia. El versionado y la CI son del repositorio.

## 0. Reglas del proceso

1. Orden: primero el 00 (web/PWA, hoy en la raíz), después los propios, los de prioridad alta y los de prioridad media.
2. Un esquema se cierra cuando cumple la definición de hecho y pasa la prueba de copia documental.
3. No se comparte documentación ni visual entre esquemas: cada uno lleva su copia.
4. El root conserva la copia inicial de `sistema-visual-normalizado/` como referencia general.
5. El catálogo se queda en 13 esquemas. Añadir otro exige retirar uno o justificarlo.
6. El repositorio se versiona globalmente; los esquemas no declaran versión propia.
7. El README global solo cataloga esquemas publicados. El resto vive en este TODO.

## 1. Decisiones de arranque

- [x] **Aprobar este TODO.** Aprobado por el usuario.
- [x] **Sin andamiaje ejecutable.** El esquema es un estándar de estilo y estructura, no un *scaffolder*; el código depende de cada proyecto.
- [x] **Sin `LICENSE` por esquema.** La licencia es del repositorio general.
- [x] **15 puntos de intención**, con los comandos adaptados al stack de cada esquema.
- [x] **Desviaciones resumidas en el README global**, con generalidades y solo las excepciones notables; no una tabla regla por regla.
- [x] **Versionado solo global.** El repositorio es lo versionable; los esquemas no llevan versión.
- [x] **CI global de documentación** (Markdown y enlaces), sin CI por esquema.
- [x] **README global solo con esquemas publicados.** El 00 será el primero.
- [x] **El root conserva la copia inicial del visual** y cada esquema lleva la suya.
- [x] **Tkinter:** binding de Olivar en `ttk` y Abel en TTF.
- [x] **IaC:** CDK en Python, orientado a datos, IA y automatización.

## 2. Catálogo

El 00, el 01, el 02, el 03, el 04, el 05, el 06, el 07, el 08, el 09, el 10 y el 11 están publicados. El último directorio, el 12, sigue vacío con `.gitkeep` y en **Pendiente**.

### Base

- [x] **00 · web-pwa-ts** — `esquemas/web-pwa-ts/` — Web/PWA · TypeScript — **Hecho**
  - Consolidado y publicado; es el esquema de referencia.

### Propios

- [x] **01 · lambda-aws-python** — `esquemas/lambda-aws-python/` — Lambda AWS · Python — **Hecho**
- [x] **02 · cli-python** — `esquemas/cli-python/` — CLI · Python — **Hecho**
- [x] **03 · escritorio-tkinter-python** — `esquemas/escritorio-tkinter-python/` — Escritorio · Python/Tkinter (binding `ttk` + Abel TTF) — **Hecho**

### Prioridad alta

- [x] **04 · api-http-python** — `esquemas/api-http-python/` — API HTTP · Python/FastAPI — **Hecho**
- [x] **05 · bot-telegram-python** — `esquemas/bot-telegram-python/` — Bot · Python/Telegram — **Hecho**
- [x] **06 · tarea-programada-python** — `esquemas/tarea-programada-python/` — Automatización programada · Python — **Hecho**
- [x] **07 · sitio-contenido-ts** — `esquemas/sitio-contenido-ts/` — Sitio de contenido · TypeScript — **Hecho**
- [x] **08 · libreria-python** — `esquemas/libreria-python/` — Librería · Python — **Hecho**

### Prioridad media

- [x] **09 · extension-navegador-ts** — `esquemas/extension-navegador-ts/` — Extensión de navegador · TypeScript — **Hecho**
- [x] **10 · etl-datos-python** — `esquemas/etl-datos-python/` — Datos/ETL · Python — **Hecho**
- [x] **11 · servidor-mcp-python** — `esquemas/servidor-mcp-python/` — Servidor MCP · Python — **Hecho**
- [ ] **12 · iac-aws** — `esquemas/iac-aws/` — Infraestructura AWS · CDK Python (datos, IA y automatización) — **Pendiente**

## 3. Definición de hecho

Aplica a cada esquema, sin excepción.

- [ ] Directorio autocontenido: README + documentos aplicables + copia visual; sin `LICENSE`, sin andamio, sin pruebas ejecutables ni CI propia.
- [ ] README del esquema: propósito, stack, cómo copiar, los 15 puntos adaptados y enlaces al resto de documentos.
- [ ] Documentos base adaptados: estructura, modularidad, nomenclatura, comentarios y apariencia; el README es el índice.
- [ ] Ampliaciones aplicables: seguridad, dependencias, testing y entrega.
- [ ] Copia propia de `sistema-visual-normalizado/`: web con CSS; Tkinter con binding `ttk` y Abel en TTF; sin interfaz, copia de referencia.
- [ ] 15 puntos de intención con comandos adaptados; desviaciones anotadas para resumirlas en el README global.
- [ ] Enlaces internos resueltos y Markdown válido.
- [ ] Prueba de copia documental: copiar a una carpeta limpia y comprobar estructura, enlaces y que no falta ningún documento.
- [ ] Enlace desde el README global cuando se publique, y estado actualizado en este TODO.

## 4. Riesgos

- Deriva entre copias: revisar el visual y los documentos al cerrar cada esquema; la redundancia es deliberada y no se resuelve con DRY.
- Catálogo inflado: 13 es el máximo; cada esquema extra cuesta mantenimiento.
- Tkinter no usa CSS: el binding `ttk` y el TTF de Abel son trabajo específico.
- Enlaces rotos al mover los documentos de la raíz al 00: comprobar antes de cerrar.
- README global tentado de listar esquemas no publicados: solo entran los cerrados.

## 5. Primer paso (completado)

Consolidar el 00 como esquema documental:

1. Crear `esquemas/web-pwa-ts/`.
2. Copiar `sistema-visual-normalizado/` (el root conserva el original).
3. Mover los diez documentos y reescribir el README como README del esquema, sin `LICENSE` ni andamio.
4. Crear el README raíz como catálogo, con el 00 como único publicado.
5. Añadir el workflow global de Markdown y enlaces.
6. Verificar enlaces y marcar el 00 como **Hecho**.

Después, seguir el orden 01 → 12.

# TODO — Catálogo de esquemas

> **Estado:** planificación. No se implementa ningún esquema hasta que este documento esté aprobado.
>
> **Modelo:** cada esquema es una base completa y autocontenida. Se copia su carpeta al root de un proyecto y funciona sola: documentos, sistema visual propio y esqueleto. La redundancia es deliberada; la coherencia se mantiene por revisión, no por herencia.

## 0. Reglas del proceso

1. Orden: primero el 00 (web/PWA, hoy en la raíz), después los propios, los de prioridad alta y los de prioridad media.
2. Ningún esquema se da por terminado sin cumplir la definición de hecho y sin la prueba de copia limpia.
3. No se comparte código ni documentación entre esquemas: cada uno lleva su copia.
4. El root conserva la copia inicial de `sistema-visual-normalizado/` como referencia general.
5. El catálogo se queda en 13 esquemas. Añadir otro exige retirar uno o justificarlo.
6. Cada esquema declara la versión del estándar que implementa.

## 1. Decisiones que bloquean el arranque

- [ ] Aprobar este TODO.
- [ ] Confirmar los stacks marcados «por confirmar»; si cambia el lenguaje, renombrar el directorio antes de empezar.
- [ ] Fijar la plantilla interna de un esquema: README, 6–10 documentos, copia visual, esqueleto, pruebas y CI.
- [ ] Fijar el estándar común (los 15 puntos de aceptación) y las desviaciones permitidas, con su motivo.
- [ ] Resolver el binding de Tkinter: paleta Olivar en `ttk`, Abel en TTF y licencia.
- [ ] Definir el comando de copia (`cp -r esquemas/<x> ../proyecto`) y el versionado.
- [ ] Definir la CI mínima (lint, test, build) por esquema.
- [ ] Confirmar que el root pasará a ser catálogo al consolidar el 00.

## 2. Catálogo

Los doce directorios nuevos existen vacíos con `.gitkeep`; el 00 sigue en la raíz. Todos los esquemas están en **Pendiente**.

### Base

- [ ] **00 · web-pwa-ts** — raíz, destino `esquemas/web-pwa-ts/` — Web/PWA · TypeScript — **Pendiente**
  - Es el conjunto actual de la raíz; se consolida el primero.

### Propios

- [ ] **01 · lambda-aws-python** — `esquemas/lambda-aws-python/` — Lambda AWS · Python (por confirmar) — **Pendiente**
- [ ] **02 · cli-python** — `esquemas/cli-python/` — CLI · Python (por confirmar) — **Pendiente**
- [ ] **03 · escritorio-tkinter-python** — `esquemas/escritorio-tkinter-python/` — Escritorio · Python/Tkinter — **Pendiente**

### Prioridad alta

- [ ] **04 · api-http-python** — `esquemas/api-http-python/` — API HTTP · Python (FastAPI, por confirmar) — **Pendiente**
- [ ] **05 · bot-telegram-python** — `esquemas/bot-telegram-python/` — Bot · Python/Telegram — **Pendiente**
- [ ] **06 · tarea-programada-python** — `esquemas/tarea-programada-python/` — Automatización programada · Python — **Pendiente**
- [ ] **07 · sitio-contenido-ts** — `esquemas/sitio-contenido-ts/` — Sitio de contenido · TypeScript — **Pendiente**
- [ ] **08 · libreria-python** — `esquemas/libreria-python/` — Librería · Python — **Pendiente**

### Prioridad media

- [ ] **09 · extension-navegador-ts** — `esquemas/extension-navegador-ts/` — Extensión de navegador · TypeScript — **Pendiente**
- [ ] **10 · etl-datos-python** — `esquemas/etl-datos-python/` — Datos/ETL · Python — **Pendiente**
- [ ] **11 · servidor-mcp-python** — `esquemas/servidor-mcp-python/` — Servidor MCP · Python — **Pendiente**
- [ ] **12 · iac-aws** — `esquemas/iac-aws/` — Infraestructura AWS · Terraform o CDK (por confirmar) — **Pendiente**

## 3. Definición de hecho

Aplica a cada esquema, sin excepción.

- [ ] Directorio autocontenido: no referencia rutas fuera de él.
- [ ] README del esquema: propósito, stack, cómo copiar, cómo ejecutar, checklist y versión del estándar.
- [ ] Documentos base adaptados: README, estructura, modularidad, nomenclatura, comentarios y apariencia.
- [ ] Ampliaciones aplicables: seguridad, dependencias, testing y entrega.
- [ ] Copia propia de `sistema-visual-normalizado/`, adaptada a la plataforma (web: CSS; Tkinter: binding; sin interfaz: copia de referencia).
- [ ] Esqueleto mínimo ejecutable.
- [ ] Comando único de pruebas y al menos una prueba por regla crítica.
- [ ] CI que ejecuta lint, test y build.
- [ ] Lista de aceptación de 15 puntos, con las desviaciones declaradas y justificadas.
- [ ] Prueba de copia: `cp -r` a una carpeta limpia, ejecutar y comprobar.
- [ ] Enlace desde el README raíz y estado actualizado en este TODO.

## 4. Riesgos

- Deriva entre copias: revisar el sistema visual y los documentos al cerrar cada esquema.
- Catálogo inflado: 13 es el máximo; cada esquema extra cuesta mantenimiento.
- Stacks supuestos: Lambda, CLI, API e IaC están por confirmar.
- Tkinter no usa CSS: exige binding propio y Abel en TTF.
- Esqueletos que no compilan: la CI y la prueba de copia son obligatorias.

## 5. Primer paso tras el ok

Consolidar el 00: copiar `sistema-visual-normalizado/` a `esquemas/web-pwa-ts/`, mover allí los diez documentos, dejar en la raíz el README de catálogo y verificar que la carpeta copiada funciona sola. Después, seguir el orden 01 → 12.

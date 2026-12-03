# Estructura

Qué decide: dónde vive cada cosa y hasta dónde se puede anidar. Es el primer fichero que se aplica, porque la estructura se crea antes que el código y no se improvisa después.

## Principio

El árbol cuenta la arquitectura antes de abrir un fichero. Si una pieza no encaja, se cambia el árbol en un *pull request* —actualizando este documento— y después se mueve el código. Nunca al revés.

## Árbol por defecto

Aplicación web en TypeScript. Cada carpeta tiene una función; no hay carpetas «por si acaso».

```text
raiz/
├─ README.md ... apariencia.md     # marco (no se edita por proyecto)
├─ package.json
├─ tsconfig.json
├─ vite.config.ts
├─ .env.example                    # variables documentadas, sin valores reales
├─ src/
│  ├─ main.ts                      # única entrada: monta la app
│  ├─ app/                         # composición, rutas, arranque
│  ├─ modulos/                     # dominio; una carpeta por módulo
│  │  └─ tareas/
│  │     ├─ tarea.ts               # modelo, reglas y casos de uso
│  │     ├─ tarea.tipos.ts
│  │     ├─ tarea.prueba.ts        # prueba unitaria junto al fuente
│  │     ├─ tareas.api.ts          # adaptador HTTP del módulo
│  │     └─ componentes/
│  │        ├─ lista-tareas.ts
│  │        └─ lista-tareas.estilos.css
│  ├─ comun/                       # utilidades puras sin dominio
│  └─ infraestructura/             # red, almacenamiento, servicios externos
├─ public/                         # se sirve tal cual: iconos, manifest, favicon
├─ pruebas/                        # integración, extremo a extremo y apoyo
├─ scripts/                        # automatización de desarrollo
├─ docs/
│  ├─ adr/                         # decisiones: 0001-titulo.md
│  └─ incidentes/                  # solo si se copia seguridad.md
└─ sistema-visual-normalizado/     # tema Olivar, copia de solo lectura
```

### Variante mínima

Script, CLI o librería sin interfaz:

```text
raiz/
├─ src/
│  ├─ index.ts                     # API pública
│  ├─ <modulo>.ts
│  └─ <modulo>.prueba.ts
├─ pruebas/
└─ scripts/
```

La variante mínima conserva las reglas de profundidad, nombres y colocación; elimina `app/`, `public/` y el tema Olivar.

## Límites

| Regla | Límite |
|---|---|
| Profundidad bajo la raíz | 4 niveles (`src/modulos/tareas/componentes/x.ts` = 4) |
| Carpetas por nivel | 8; si hay más, se agrupan por tema |
| Ficheros por carpeta | 15; si hay más, se subdivide por tema |
| Carpetas de primer nivel | Solo las del árbol; una nueva exige justificación en el PR |

## Qué va en cada carpeta

| Carpeta | Contiene | No contiene |
|---|---|---|
| `src/app/` | Composición, rutas, providers | Lógica de dominio |
| `src/modulos/` | Un módulo por carpeta: modelo, casos de uso, adaptadores y componentes | Código compartido entre dominios |
| `src/comun/` | Funciones puras sin dominio: fechas, formato, validación genérica | Reglas de negocio, acceso a red |
| `src/infraestructura/` | Implementaciones de red, almacenamiento y servicios externos | Decisiones de presentación |
| `public/` | Ficheros que se sirven sin transformar | Código fuente, imágenes que importa un componente |
| `pruebas/` | Integración, extremo a extremo y constructores de apoyo | Pruebas unitarias |
| `scripts/` | Automatización puntual o de desarrollo | Código de la aplicación |
| `docs/adr/` | Decisiones con fecha y alternativas | Documentación de API generada |
| `docs/incidentes/` | Incidentes de seguridad, si se copia `seguridad.md` | Registro rutinario |
| `sistema-visual-normalizado/` | Copia íntegra del tema Olivar | Cambios locales |

## Dirección de dependencias

- `comun/` no importa de ninguna otra carpeta del proyecto.
- `modulos/` importa de `comun/` y de `infraestructura/` solo a través de interfaces.
- `app/` compone y puede importar de todo; nadie importa de `app/`.
- `infraestructura/` implementa interfaces y no importa de `app/` ni de componentes.

Una dependencia en sentido contrario es un error de estructura, no un detalle de estilo.

## Colocación

- Prueba unitaria junto al fuente: `tarea.prueba.ts`.
- Prueba de integración o extremo a extremo en `pruebas/`: `tareas.integracion.prueba.ts`.
- Componente y sus estilos juntos, en `componentes/`.
- Imagen que importa un componente: `medios/` dentro del módulo. Imagen servida tal cual: `public/`.
- Decisión relevante: `docs/adr/0001-titulo.md`, con contexto, decisión y consecuencias.
- Script recurrente: comando en `package.json`; script de una sola vez: `scripts/`.
- Configuración en la raíz (`package.json`, `tsconfig.json`, `vite.config.ts`, `.env.example`); nunca dentro de `src/`.
- Nada generado se versiona: `dist/`, `node_modules/`, `coverage/`.

## Carpetas prohibidas

`utils/`, `helpers/`, `misc/`, `common/`, `temp/`, `old/`, `backup/`, `new/`, `varios/`. Son cajones de sastre: el nombre no dice qué contienen y el agente mete cualquier cosa. Se sustituyen por una carpeta con nombre de dominio (`tareas/`) o por un fichero con nombre de acción (`formatear-fecha.ts`).

`comun/` es la única excepción y tiene límites: solo funciones puras, cada fichero nombrado por lo que hace, y como máximo cinco ficheros. Si crece, se convierte en módulo.

## Ejemplo

Correcto:

```text
src/modulos/tareas/
├─ tarea.ts
├─ tarea.prueba.ts
├─ tareas.api.ts
└─ componentes/lista-tareas.ts
```

Incorrecto:

| Ruta | Problema |
|---|---|
| `src/utils.ts` | Cajón de sastre |
| `src/modulos/tareas/lista-tareas.spec.ts` | Sufijo de prueba no previsto |
| `src/componentes/lista-tareas.ts` | Componente fuera de su módulo |
| `src/modulos/tareas/api/red/http/cliente.ts` | Cinco niveles: supera el límite |
| `src/app/tarea.ts` | Lógica de dominio en la composición |

## Verificación

- [ ] Cada fichero nuevo tiene carpeta prevista en este documento.
- [ ] No se ha creado una carpeta de primer nivel sin actualizar este fichero.
- [ ] Profundidad ≤ 4, ≤ 8 carpetas por nivel, ≤ 15 ficheros por carpeta.
- [ ] Ninguna carpeta prohibida ni dependencia en sentido contrario.

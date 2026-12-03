# Apariencia

Qué decide: el aspecto del código y los detalles que no encajan en los demás ficheros: formato, imports, errores, registro, modismos y CSS. Solo entran reglas con consecuencias verificables.

## Perfil del stack

Única sección que cambia entre proyectos.

- Lenguaje: TypeScript 5 en modo `strict`.
- Entorno: navegador; objetivo ES2022.
- Empaquetado: Vite.
- Formato: Prettier; lint: ESLint + typescript-eslint.
- Pruebas: Vitest.
- Estilos: CSS plano con tokens de Olivar (`sistema-visual-normalizado/`).

Si el proyecto usa otro stack, se reescribe esta sección y los ejemplos; las reglas de estructura, tamaño, nombres y comentarios no cambian.

## Formato

Prettier es la autoridad y no se discute en revisión.

| Opción | Valor |
|---|---|
| Ancho de línea | 100 |
| Indentación | 2 espacios |
| Comillas | Simples en TS/JS; dobles en HTML y CSS |
| Punto y coma | Sí |
| Coma final | `all` |
| Fin de línea | `LF` |
| Newline final | Sí |
| Paréntesis en flecha | Siempre (`arrowParens: "always"`) |

El formateador se ejecuta antes de cada commit. Un cambio que solo reformatea se separa del cambio funcional.

## Imports

Cinco grupos, separados por una línea en blanco y ordenados alfabéticamente dentro de cada grupo:

1. Módulos nativos de Node (`node:`).
2. Dependencias externas.
3. Módulos internos con alias (`@/`).
4. Rutas relativas.
5. Estilos y recursos.

```ts
import { readFile } from 'node:fs/promises'

import { z } from 'zod'

import type { Tarea } from '@/modulos/tareas/tarea.tipos'
import { calcularTotal } from '@/modulos/pedidos/calcular-total'

import './tarea.estilos.css'
```

- `import type` para lo que solo se usa como tipo.
- Sin comodines (`import * as`) salvo namespaces reales.
- Sin `require`.
- Exportaciones con nombre. `export default` solo donde la herramienta lo exige (configuración de Vite, routers).
- Sin dependencias circulares; si aparecen, se resuelve la estructura, no se añade un barrel.

## Errores

- Se lanza `ErrorDeDominio` con un código estable y un mensaje en español.
- Prohibido lanzar cadenas (`throw 'error'`) o errores sin mensaje.
- `catch (error: unknown)` y estrechamiento antes de usarlo.
- Prohibido el `catch` vacío. Si se ignora un error, se comenta el motivo.
- Las promesas no se silencian: `void` solo con comentario y en un punto controlado.
- Los errores se capturan en el límite (interfaz, API), no en cada capa.

```ts
export class ErrorDeDominio extends Error {
  constructor(
    readonly codigo: string,
    mensaje: string,
  ) {
    super(mensaje)
    this.name = 'ErrorDeDominio'
  }
}
```

## Registro

- Prohibido `console.log` en `src/`; solo existe el módulo `registro`.
- Se registran eventos, no frases: `registro.info('tarea.creada', { id })`.
- Niveles: `debug` en desarrollo, `info` para flujo, `warn` para lo recuperable, `error` para lo que requiere atención.
- Nunca se registran secretos, tokens, correos, teléfonos ni nombres completos.
- En producción no se registra el objeto completo: identificadores y códigos.

## TypeScript

- `strict: true` y `noUncheckedIndexedAccess: true`.
- Prohibido `any`. Para datos externos se usa `unknown` y una guarda.
- Prohibido `@ts-ignore`; si es imprescindible, `@ts-expect-error` con el motivo en la misma línea.
- Prohibido `as` salvo en la frontera ya validada; prohibido el `!` de no-nulo.
- `readonly` por defecto en propiedades y arrays.
- Uniones discriminadas en lugar de `enum`.
- `as const` para constantes y tablas de configuración.
- Funciones puras por defecto; los efectos, en los bordes del módulo.

## Modismos

- `const` antes que `let`; nunca `var`.
- Salidas tempranas; el camino feliz a la izquierda.
- `async/await`, no cadenas de `.then`.
- Sin clases salvo que haya estado y comportamiento juntos.
- Sin optimización sin medida.
- Sin comentarios que justifiquen deuda técnica: se abre un issue.
- `for...of` para colecciones; `map`/`filter`/`reduce` para transformaciones.
- Comparaciones estrictas (`===`, `!==`).

## CSS e interfaz

- Solo tokens de **Olivar** (`sistema-visual-normalizado/tokens.css`). Ningún hexadecimal, `rgb()` ni nombre de color fuera de `:root`.
- Tonos nuevos con `color-mix()` sobre un token existente, nunca inventados.
- Sin estilos en línea salvo variables dinámicas de posición o tamaño.
- Clases en `kebab-case`, BEM ligero: `tarjeta`, `tarjeta__titulo`, `boton--peligro`.
- Sin `!important`; si hace falta, la especificidad está mal.
- Mobile-first; breakpoint principal 430 px.
- Objetivos táctiles de 44 px, `:focus-visible` siempre visible y `prefers-reduced-motion` respetado.
- Tipografía autoalojada: `fuentes.css` antes que los estilos de componentes, sin CDN.
- Contraste mínimo 4,5:1 para texto y 3:1 para texto grande.

Si el proyecto no tiene interfaz, esta sección no aplica.

## Ejemplo

Incorrecto:

```ts
let total: any = 0
lineas.forEach(function (linea) {
  if (linea) {
    total += linea.precio * linea.cantidad
  }
})
```

Correcto:

```ts
const total = lineas.reduce(
  (suma, linea) => suma + linea.precio * linea.cantidad,
  0,
)
```

## Verificación

- [ ] Prettier y ESLint pasan sin cambios pendientes.
- [ ] Imports agrupados, ordenados y sin comodines.
- [ ] Sin `any`, `@ts-ignore`, `!` ni `catch` vacíos.
- [ ] Sin `console.log` fuera del módulo de registro.
- [ ] La interfaz usa solo tokens de Olivar y cumple accesibilidad.

# Modularidad

Qué decide: cuándo una página, un componente o una función es demasiado grande y cuándo se divide. Es donde más se desvía un agente, así que los límites son números, no adjetivos.

## Límites

| Unidad | Mínimo | Máximo | Cómo se mide |
|---|---:|---:|---|
| Página o layout | — | 250 líneas | Líneas totales, frontmatter incluido |
| Componente `.astro` | — | 250 líneas | Líneas totales, script incluido |
| Módulo TypeScript | 40 | 250 líneas | Líneas totales, comentarios incluidos |
| Función | — | 40 líneas | Del `function` a la llave de cierre |
| Parámetros | — | 4 | Posicionales y opcionales; un objeto cuenta como uno |
| Anidamiento | — | 3 niveles | `if`/`for`/`try`/`switch` dentro de una función |
| Complejidad ciclomática | — | 10 | Ramas + 1 (`complexity` de ESLint) |
| Símbolos públicos | 1 | 5 | Exportaciones por módulo |
| Artículo | — | Un tema por fichero | Sin límite de palabras; con resumen, fecha y etiquetas |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `content.config.ts`, configuración, scripts de build, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_paginas`, `utilidades_sitio` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- La página supera 250 líneas o mezcla varias secciones no relacionadas.
- El componente tiene más de 5 props o más de un bloque de estado.
- El módulo supera 250 líneas o 5 exportaciones.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- La página consulta la colección, transforma datos y pinta tres secciones distintas.
- Para entender una parte hay que leer el fichero entero.

## No dividir cuando

- El componente tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un componente nuevo con un `<div>` y un slot.
- Se crea una dependencia circular.
- Se duplican tipos, props o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener.

## Componentes y páginas

- Una página orquesta: obtiene datos, compone layout y componentes; no contiene estilos de presentación complejos.
- Un componente recibe props tipadas y pinta; no consulta colecciones salvo que sea un componente de listado explícito.
- Un layout define la estructura común y los metadatos; no conoce el contenido concreto de una página.
- Los props se tipan con una interfaz; sin `any` y sin props opcionales sin valor por defecto.
- Los componentes sin estado no llevan `client:*`; una isla se justifica y se documenta.
- El CSS de un componente usa tokens y clases con nombre; no se inventan colores.

## Funciones

- Una función, un nivel de abstracción: o transforma datos, o formatea, o calcula; no las tres cosas.
- Máximo 4 parámetros. A partir de ahí, un objeto con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento: dos funciones o un parámetro con nombre.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; el acceso a `getCollection` vive en la página, no en `nucleo/`.
- El nombre empieza por verbo: `formatear_fecha`, `calcular_slug`, `construir_metadatos`.

## Excepciones

Solo para `content.config.ts`, configuración, scripts de build, código generado y fixtures. Se marcan en la cabecera:

```ts
// excepcion-modularidad: esquema de contenido, sin lógica de presentación
```

Aun con excepción, ningún fichero supera 400 líneas.

## Ejemplo

Incorrecto: una página de artículo de 300 líneas que consulta la colección, calcula metadatos, pinta cabecera, contenido, autor, relacionados, comentarios y pie.

Correcto:

```text
src/
├─ pages/articulos/[...slug].astro      # ruta y consulta        (~100 líneas)
├─ layouts/articulo.astro              # estructura del artículo (~120 líneas)
├─ components/
│  ├─ cabecera-articulo.astro          # título y fecha          (~60 líneas)
│  └─ articulos-relacionados.astro     # relacionados             (~70 líneas)
└─ nucleo/construir-metadatos.ts        # SEO                      (~80 líneas)
```

Función incorrecta: cuatro parámetros, tres niveles y mezcla de formato con DOM.

```ts
function procesar(articulo: any, etiquetas: string[], activo: boolean, limite: number) {
  if (activo) {
    for (const etiqueta of etiquetas) {
      if (etiqueta) {
        if (limite > 0) {
          document.querySelector(`#${etiqueta}`)?.remove()
        }
      }
    }
  }
}
```

Función correcta: cálculo puro, una responsabilidad y parámetros con nombre.

```ts
interface OpcionesFiltro {
  readonly etiquetas: readonly string[]
  readonly limite: number
}

export function filtrarEtiquetas({ etiquetas, limite }: OpcionesFiltro): string[] {
  return etiquetas
    .map((etiqueta) => etiqueta.trim())
    .filter((etiqueta) => etiqueta.length > 0)
    .slice(0, limite)
}
```

## Verificación

- [ ] Ninguna página, layout o componente supera 250 líneas.
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada componente tiene una responsabilidad y props tipadas.
- [ ] Las islas `client:*` están justificadas.
- [ ] No hay dependencias circulares.

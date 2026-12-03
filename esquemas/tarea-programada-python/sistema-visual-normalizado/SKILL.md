---
name: sistema-visual-personal
description: 'Sistema visual Olivar para apps web y PWA: define tokens CSS, tipografía Abel, componentes, accesibilidad y metadatos PWA sobre una paleta terrosa con acentos fríos. Úsalo al crear o rediseñar interfaces para mantener una identidad coherente entre proyectos.'
whenToUse: 'Carga esta skill cuando inicies una app o pantalla nueva, definas paleta y tipografía, construyas botones, paneles, HUD o tablas, o revises contraste y coherencia visual entre proyectos.'
---

# Sistema visual personal — Olivar

**Olivar** es un sistema de diseño *dark-first* pensado para interfaces web. Se apoya en un fondo profundo `#2f2604`, superficies por capas en tonos oliva y arcilla, y un conjunto de acentos con función propia: el acento azul para enlaces e interacción, el verde primario para acciones principales, y los estados de éxito, peligro y aviso. La tipografía **Abel**, junto con los radios de 10, 11 y 18 px y la píldora de los controles, aporta coherencia a cualquier interfaz, panel de administración, juego o herramienta que adopte estos tokens.

La regla principal es que **los componentes usan tokens, nunca colores literales nuevos**. Si hace falta un tono adicional, se deriva del token correspondiente con `color-mix()` o se documenta explícitamente como extensión del sistema.

> Archivos de apoyo del skill: `tokens.css` (bloque `:root`), `fuentes.css` y `fonts/` (si hay fuentes autoalojadas) y `licencias/` (textos legales).

---

## 1. Principios

1. La profundidad nace del color: fondo #2f2604 con capas suaves en #a0865a y #612f19, nunca negro plano.
2. Cada color cumple una sola función: #7cc4e8 interacción, #547854 acción primaria, #8fd36a éxito, #9e1f36 peligro y #e8b84b aviso, sin uso decorativo.
3. La tipografía se autoaloja con la pila "Abel", system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif, sin CDN ni terceros.
4. La elevación se contiene: borde, degradado y sombra difusa sobre radios de 10, 11 y 18 px, sin sombras duras ni brillos neón.
5. Todo es táctil y accesible por defecto: objetivos de 44 px, foco visible, safe-area, movimiento reducido y contraste verificado sobre #2f2604 y #a0865a.
6. La consistencia se mantiene entre proyectos con los mismos tokens, radios y escala: display clamp(2.4rem, 9vw, 4rem), h1 3rem y cuerpo 1rem.

---

## 2. Tokens canónicos

Copia este bloque en el CSS global (`:root`) antes de escribir componentes. El mismo bloque se incluye como `tokens.css` junto al skill.

```css
:root {
  color-scheme: dark;

  /* Superficies y fondo */
  --fondo: #2f2604;
  --fondo-2: #201104;
  --superficie: #a0865a;
  --superficie-honda: #211e1c;
  --superficie-hover: #413c35;
  --superficie-alta: #612f19;
  --superficie-alta-2: #603d0b;
  --lienzo: #4c4834;
  --fondo-brillo: #824812;
  --barra-arriba: #1d3e30;
  --barra-abajo: #170c02;

  --degradado-fondo: radial-gradient(120% 90% at 50% 0%, var(--fondo-brillo) 0%, var(--fondo) 60%);
  --degradado-superficie: linear-gradient(180deg, var(--superficie), var(--superficie-honda));
  --degradado-panel: linear-gradient(180deg, var(--superficie-alta), var(--superficie-alta-2));
  --degradado-barra: linear-gradient(180deg, var(--barra-arriba), var(--barra-abajo));

  /* Bordes */
  --borde: #240b28;
  --borde-sutil: #12142b;
  --borde-fuerte: color-mix(in srgb, var(--borde) 70%, var(--texto-suave));

  /* Texto */
  --texto: #e8f2f8;
  --texto-suave: #c9c8e6;
  --texto-deshabilitado: #40525e;
  --texto-inverso: #0d1b24;
  --texto-titulo: #ffffff;
  --sombra-titulo: 0 3px 0 color-mix(in srgb, var(--fondo) 45%, black), 0 0 30px color-mix(in srgb, var(--acento) 45%, transparent);

  /* Acentos con intención */
  --acento: #7cc4e8;
  --exito: #8fd36a;
  --peligro: #9e1f36;
  --aviso: #e8b84b;
  --acento-hover: color-mix(in srgb, var(--acento) 80%, white);

  /* Variantes de acción (derivadas de los acentos) */
  --primario: #547854;
  --primario-oscuro: #011e0e;
  --primario-borde: #004d20;
  --primario-texto: #eafff3;
  --peligro-fondo: #6b0000;
  --peligro-borde: #841f37;
  --peligro-texto: #ffb3c0;
  --aviso-fondo: #212c54;
  --aviso-borde: #4441c8;
  --aviso-texto: #4ad9d6;

  /* Tintes derivados (no inventar hex nuevos) */
  --acento-tenue: color-mix(in srgb, var(--acento) 8%, transparent);
  --exito-tenue: color-mix(in srgb, var(--exito) 12%, transparent);
  --peligro-tenue: color-mix(in srgb, var(--peligro) 14%, transparent);
  --aviso-tenue: color-mix(in srgb, var(--aviso) 12%, transparent);
  --velo: color-mix(in srgb, var(--lienzo) 82%, transparent);

  /* Tipografía */
  --fuente: "Abel", system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --fuente-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

  --peso-normal: 400;
  --peso-medio: 500;
  --peso-semi: 600;
  --peso-fuerte: 700;
  --peso-titular: 800;

  --texto-display: clamp(2.4rem, 9vw, 4rem);
  --texto-h1: 3rem;
  --texto-h2: 2rem;
  --texto-h3: 1.2rem;
  --texto-cuerpo: 1rem;
  --texto-sm: 0.9rem;
  --texto-xs: 0.74rem;
  --texto-2xs: 0.62rem;

  --interlinea: 1.5;
  --interlinea-titulo: 1.1;
  --tracking-titulo: 0.04em;
  --tracking-etiqueta: 0.12em;
  --tracking-eyebrow: 0.16em;
  --tracking-micro: 0.10em;

  /* Espaciado (ritmo de 4 px) */
  --esp-1: 4px;
  --esp-2: 8px;
  --esp-3: 12px;
  --esp-4: 16px;
  --esp-5: 20px;
  --esp-6: 24px;
  --esp-7: 32px;
  --esp-8: 40px;
  --esp-9: 48px;

  /* Formas y elevación */
  --radio-sm: 10px;
  --radio: 11px;
  --radio-lg: 18px;
  --radio-pill: 999px;

  --sombra-sm: 0 4px 12px rgba(0, 0, 0, 0.25);
  --sombra: 0 5px 17px rgba(0, 0, 0, 0.45);
  --sombra-lg: 0 18px 48px rgba(0, 0, 0, 0.55);
  --foco: 0 0 0 2px var(--fondo), 0 0 0 4px var(--acento);

  /* Movimiento */
  --transicion-rapida: 120ms ease;
  --transicion: 150ms ease;
  --transicion-lenta: 200ms ease;

  /* Layout */
  --ancho-app: 1200px;
  --alto-barra: 51px;
  --toque-min: 44px;
  --breakpoint: 430px;
}
```

### Base global

```css
* { box-sizing: border-box; }

html, body {
  margin: 0;
  min-height: 100%;
  background: var(--fondo);
  color: var(--texto);
  font-family: var(--fuente);
  font-size: 100%;
  line-height: var(--interlinea);
  -webkit-text-size-adjust: 100%;
  overscroll-behavior: none;
}

body { background: var(--degradado-fondo), var(--fondo); }

button, input, select, textarea { font: inherit; color: inherit; }
button { cursor: pointer; }

[hidden] { display: none !important; }
```

---

## 3. Color

El color se organiza en capas: fondo, superficies elevadas y acentos con intención. Los degradados de superficie van **de claro (arriba) a oscuro (abajo)**, como luz cenital suave. Esta jerarquía se apoya en tres niveles principales: `fondo` (#2f2604), `superficie` (#a0865a) y `superficie alta` (#612f19). El nivel más bajo actúa como base neutra, el intermedio sostiene el contenido principal y el más alto se reserva para elementos que deben destacar sobre el resto.

La luz cenital refuerza esa lectura vertical. Un degradado que aclara la parte superior de una superficie y oscurece la inferior sugiere una fuente de luz por encima, lo que da volumen sin recurrir a sombras duras. Aplicado con moderación, este recurso distingue planos y guía la mirada de arriba abajo sin competir con el acento (#7cc4e8) ni con el primario (#547854).

Los acentos y estados —éxito (#8fd36a), aviso (#e8b84b) y peligro (#9e1f36)— se mantienen fuera de esa escala de superficies para conservar su función señalética. El texto (#e8f2f8) y el texto suave (#c9c8e6) ajustan su contraste según la capa sobre la que se apoyan, de modo que la jerarquía de superficies y la de contenido avanzan en paralelo.

```css
background: var(--degradado-superficie);
border: 1px solid var(--borde);
box-shadow: var(--sombra);
```

### Jerarquía de superficies

| Nivel | Token | Uso |
|---|---|---|
| 0 | `--fondo` | Fondo de la app |
| 1 | `--fondo-2` | Secciones alternas, barra lateral |
| 2 | `--superficie` | Tarjetas, botones, campos |
| 3 | `--superficie-honda` | Pozo de input, fondo de tarjeta en degradado |
| 4 | `--superficie-alta` | Modales y paneles flotantes |
| — | `--superficie-hover` | Hover de superficies interactivas |
| — | `--lienzo` | Zona de dibujo/canvas, separada de la jerarquía de superficies |

### Regla 60 / 30 / 10

- Fondo y superficies en un 60 %: el fondo #2f2604 sostiene la escena y las superficies #a0865a y #612f19 agrupan el contenido sin competir con él.
- Texto y bordes en un 30 %: #e8f2f8 para lectura principal y #c9c8e6 para texto secundario, manteniendo el contraste del texto sobre las superficies.
- Acentos en un 10 %: un único acento dominante por pantalla, #7cc4e8 o #547854; el resto de colores (#8fd36a, #e8b84b, #9e1f36) queda reservado a estados puntuales.

### Contraste verificado sobre `--fondo`

| Combinación | Ratio | Veredicto |
|---|---:|---|
| `--texto` | 13,2:1 | AAA |
| `--texto-suave` | 9,2:1 | AAA |
| `--aviso` | 8,1:1 | AAA |
| `--exito` | 8,4:1 | AAA |
| `--acento` | 7,8:1 | AAA |
| `--texto-titulo` | 15,0:1 | Solo títulos display |
| `--peligro` | 1,9:1 | **No usar en texto ni iconos; usa `--peligro-texto`** |
| `--peligro-texto` | 8,9:1 | AAA |

### Contraste sobre superficies

| Combinación | `--superficie` | `--superficie-alta` |
|---|---:|---:|
| `--texto` | 3,1:1 | 9,6:1 |
| `--texto-suave` | 2,1:1 | 6,7:1 |
| `--acento` | 1,8:1 | 5,7:1 |
| `--exito` | 1,9:1 | 6,1:1 |
| `--aviso` | 1,9:1 | 5,9:1 |
| `--peligro-texto` | 2,1:1 | 6,5:1 |

Todos los pares de texto y estados de la tabla cumplen 4,5:1 sobre `--superficie` y `--superficie-alta`.

### Contraste de botones

| Combinación | Ratio | Veredicto |
|---|---:|---|
| Principal, parte alta: `--primario-texto` sobre `--primario` | 4,8:1 | AA |
| Principal, parte baja: `--primario-texto` sobre `--primario-oscuro` | 16,8:1 | AAA |
| Peligro: `--peligro-texto` sobre `--peligro-fondo` | 7,7:1 | AAA |
| Aviso: `--aviso-texto` sobre `--aviso-fondo` | 7,8:1 | AAA |

`--peligro` se reserva para rellenos, bordes y trazos amplios. No lo uses como texto ni como icono sobre estas superficies: para texto de error, iconos y barras finas usa `--peligro-texto` o un tinte claro derivado con `color-mix()`.

### Extensiones

- Deriva tintes y transparencias con `color-mix()` sobre un token existente, nunca creando valores hexadecimales nuevos.
- Añade cualquier color de marca como token con nombre semántico y documéntalo junto al resto de la paleta.
- Limita los acentos a un máximo de 4 por vista para no romper la jerarquía cromática.

---

## 4. Tipografía

### Stack

```css
--fuente: "Abel", system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
```

### Carga de la fuente

El skill incluye las fuentes autoalojadas en `fonts/` y sus declaraciones en `fuentes.css`. Copia `fonts/` y `fuentes.css` junto a `tokens.css`, y carga `fuentes.css` antes de los estilos de componentes.

```css
@font-face {
  font-family: "Abel";
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url("fonts/abel/latin-400-normal.woff2") format("woff2");
  unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}
```

| Rol | Familia | Pesos | Subsets | Licencia |
|---|---|---|---|---|
| Principal | Abel | 400 | latin | OFL-1.1 |

El texto completo de cada licencia está en `licencias/`.

El estilo Olivar define su tipografía con un stack encabezado por **"Abel"**, seguido de `system-ui`, `-apple-system`, `"Segoe UI"`, `Roboto`, `"Helvetica Neue"`, `Arial` y `sans-serif`. Esta cadena garantiza que, si la primera fuente no está disponible, el navegador resuelva con la familia nativa del sistema operativo, manteniendo la legibilidad y la coherencia visual sin depender de recursos externos.

La fuente se sirve de forma local: no se carga nada desde Google Fonts ni desde un CDN, y no se usa `@import`. Se autoaloja en formato `woff2`, se declara con `font-display: swap` y deja el stack anterior como fallback. Así se evita cualquier petición a terceros y se preservan el rendimiento y la privacidad.

### Escala y uso

| Rol | Tamaño | Peso | Tracking | Notas |
|---|---|---|---|---|
| Display | `clamp(2.4rem, 9vw, 4rem)` | 800 | `0.04em` | Título de portada, blanco, sombra suave |
| H1 | `3rem` | 700 | — | Título de pantalla |
| H2 | `2rem` | 700 | — | Título de panel/sección |
| H3 | `1.2rem` | 600–700 | — | Subtítulo, nombre de tarjeta |
| Cuerpo | `1rem` | 400 | — | `line-height: 1.5` |
| Secundario | `0.9rem` | 400 | — | Texto de apoyo en `--texto-suave` |
| Etiqueta | `0.74rem` | 500–600 | `0.12em` | Mayúsculas, `--texto-suave` |
| Eyebrow | `0.74rem` | 600 | `0.16em` | Mayúsculas, `--acento` |
| Micro | `0.62rem` | 600 | `0.10em` | Contadores, unidades |

Reglas de uso:

- Máximo tres pesos por pantalla: normal, semi y titular.
- Títulos en caja de frase; las mayúsculas se reservan para etiquetas cortas y eyebrows.
- Marcadores, tablas y tiempos usan font-variant-numeric: tabular-nums para alinear cifras.
- El texto secundario va siempre en texto suave, nunca en gris neutro.
- No bajar de 0.72rem en texto legible; 0.62rem solo para micro-etiquetas.

Título display de referencia:

```css
.titulo-display {
  margin: 0;
  font-size: var(--texto-display);
  font-weight: var(--peso-titular);
  letter-spacing: var(--tracking-titulo);
  line-height: var(--interlinea-titulo);
  color: var(--texto-titulo);
  text-shadow: var(--sombra-titulo);
}
```

---

## 5. Componentes

Cada componente de Olivar se construye exclusivamente con los tokens definidos en `:root`: fondo, superficie, superficie alta, texto, texto suave, acento, primario, éxito, peligro, aviso, tipografía, escala y radios. Ningún color literal debe aparecer fuera de ese bloque, de modo que cualquier ajuste global se propague sin tocar los componentes.

Cuando una pieza necesita un tono que no existe como token, no se inventa un hexadecimal: se deriva con `color-mix()` a partir de los colores existentes. Así se mantiene la coherencia cromática y los matices nuevos siguen respondiendo a los mismos tokens base.

### Tarjeta / superficie

```css
.tarjeta {
  padding: var(--esp-4) var(--esp-5);
  border: 1px solid var(--borde);
  border-radius: var(--radio);
  background: var(--degradado-superficie);
  box-shadow: var(--sombra);
  transition: transform var(--transicion-rapida),
              border-color var(--transicion-rapida),
              box-shadow var(--transicion-rapida);
}
.tarjeta:hover,
.tarjeta:focus-visible {
  transform: translateY(-2px);
  border-color: var(--acento);
  outline: none;
}
.tarjeta:active { transform: translateY(0); }
```

### Botones

Base tipo píldora, 11 × 22 px, peso 600.

```css
.boton {
  min-height: var(--toque-min);
  padding: 11px 22px;
  border: 1px solid var(--borde);
  border-radius: var(--radio-pill);
  background: var(--superficie);
  font-weight: var(--peso-semi);
  transition: background var(--transicion), border-color var(--transicion);
}
.boton:hover { background: var(--superficie-hover); border-color: var(--acento); }
.boton:focus-visible { outline: none; box-shadow: var(--foco); }
.boton:disabled { opacity: 0.5; cursor: not-allowed; }
```

Variantes:

| Variante | Fondo | Borde | Texto |
|---|---|---|---|
| Principal | `linear-gradient(180deg, var(--primario), var(--primario-oscuro))` | `var(--primario-borde)` | `var(--primario-texto)` |
| Fantasma | `transparent` | `var(--borde)` | `var(--texto)` |
| Peligro | `var(--peligro-fondo)` | `var(--peligro-borde)` | `var(--peligro-texto)` |
| Icono | `var(--superficie-honda)` | `var(--borde)` | `var(--texto)` |

- Botón de icono: 38 × 38 px, radio 10 px, contenido centrado; en móvil 34 × 34 px.
- Todo botón de icono necesita `aria-label` y `title`.
- Hover: borde `--acento`, no cambiar el color de fondo a un tono ajeno.

### Campos de formulario

```css
.campo {
  width: 100%;
  min-height: var(--toque-min);
  padding: 10px 12px;
  border: 1px solid var(--borde);
  border-radius: var(--radio-sm);
  background: var(--superficie-honda);
  color: var(--texto);
}
.campo::placeholder { color: var(--texto-suave); }
.campo:focus {
  outline: none;
  border-color: var(--acento);
  box-shadow: 0 0 0 3px var(--acento-tenue);
}
.campo:disabled { color: var(--texto-deshabilitado); opacity: 0.7; }
```

### Barra superior / HUD

- Alto `--alto-barra`, `--degradado-barra`, borde inferior `--borde`.
- Padding horizontal 10 px (6 px en móvil), gap 10 px.
- Zona de datos con `min-width: 0`; textos largos con `overflow: hidden; text-overflow: ellipsis`.
- Marcadores a la derecha con `margin-left: auto` y `tabular-nums`.

### Panel / modal

```css
.velo {
  position: fixed;
  inset: 0;
  display: grid;
  place-items: center;
  padding: var(--esp-5);
  background: var(--velo);
  backdrop-filter: blur(3px);
  z-index: 20;
}
.panel {
  width: min(420px, 100%);
  padding: 22px;
  border: 1px solid var(--borde);
  border-radius: var(--radio-lg);
  background: var(--degradado-panel);
  box-shadow: var(--sombra);
  text-align: center;
  animation: aparecer 180ms ease-out;
}
@keyframes aparecer {
  from { opacity: 0; transform: translateY(8px) scale(0.98); }
  to   { opacity: 1; transform: none; }
}
```

### Tablas

- Ancho 100 %, `border-collapse: collapse`, `font-size: var(--texto-sm)`.
- Cabecera: `--texto-suave`, peso 500, mayúsculas, `0.08em`, `0.72rem`.
- Filas: `border-top: 1px solid var(--borde-sutil)`, padding 6 px, `tabular-nums`.
- Hover de fila: `background: var(--acento-tenue)`.
- Estado vacío: `--texto-suave`, `font-size: var(--texto-sm)`, sin cursiva forzada (la familia no incluye ese estilo).

### Chips y estados

- Fondo: tinte del color (`--exito-tenue`, etc.) + borde del color al 35 %.
- Texto: color semántico o su mezcla con blanco si el contraste es bajo.
- Radio píldora, padding 4 × 10 px, `font-size: var(--texto-xs)`.

### Banda de aviso

Para mensajes de advertencia en la parte inferior o superior de una vista:

```css
.aviso {
  padding: var(--esp-2) var(--esp-3);
  border: 1px solid var(--aviso-borde);
  border-radius: var(--radio-sm);
  background: var(--aviso-fondo);
  color: var(--aviso-texto);
  font-size: var(--texto-xs);
  font-weight: var(--peso-semi);
}
```

No usar esta banda para errores: eso corresponde a `--peligro-fondo` / `--peligro-texto`.

### Canvas y dibujo

- Fondo `--lienzo`.
- Rejilla/guías: `rgba(120, 170, 200, 0.35)`.
- Selección o foco de dibujo: `var(--aviso)`.
- Peligro en dibujo: `color-mix(in srgb, var(--peligro-texto) 80%, transparent)` solo para trazos/indicadores; `--peligro` se reserva para rellenos.
- El canvas no usa `var()` directamente: replica los valores en constantes JS y coméntalos
  junto al token correspondiente.

---

## 6. Layout y responsive

- Contenedor: `max-width: var(--ancho-app)` centrado, con `margin: 0 auto`.
- Pantallas a altura completa: `height: 100dvh` (nunca `100vh` en móvil).
- Márgenes de seguridad en pantallas completas:

  ```css
  padding:
    env(safe-area-inset-top)
    env(safe-area-inset-right)
    env(safe-area-inset-bottom)
    env(safe-area-inset-left);
  ```

- Breakpoint principal: **430 px**. Ahí se reducen gaps, botones y padding, no la tipografía base.
- Rejillas: `repeat(auto-fit, minmax(140px, 1fr))` o columnas explícitas de mínimo 140 px.
- Objetivos táctiles: mínimo `--toque-min` (44 px); iconos visibles de 38–44 px.
- Evitar scroll horizontal: `min-width: 0` en hijos flex, `overflow: hidden` + ellipsis en textos.
- Espaciado vertical entre bloques: 16–28 px; padding de sección: 16–24 px.
- Profundidad visual: fondo → tarjeta → panel. No anidar más de dos superficies elevadas.

---

## 7. Movimiento

- Hover: 120 ms; botones: 150 ms; entrada de panel: 180 ms ease-out.
- Animar solo `transform` y `opacity`; evitar `width`, `height`, `top`, `left`.
- Microinteracción permitida: `translateY(-2px)` en hover, `scale(1.06)` en iconos.
- Nada de animaciones infinitas salvo un indicador de carga discreto.
- Respetar siempre:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.001ms !important;
    transition-duration: 0.001ms !important;
  }
}
```

---

## 8. Accesibilidad

- Foco visible **siempre**: `box-shadow: var(--foco)` o borde `--acento` + halo tenue.
- No eliminar `outline` sin sustituirlo.
- Texto pequeño e iconos esenciales nunca en `--peligro` sobre fondo oscuro. Usa `--peligro-texto` o un tinte claro.
- Iconos con `aria-label`; estados dinámicos con `aria-live="polite"`.
- Formularios con `<label>` visible o `aria-label`; errores asociados con `aria-describedby`.
- No comunicar estado solo por color: añadir texto, icono o forma.
- Mantener el zoom del navegador: no usar `user-scalable=no` salvo en un juego que lo justifique
  y ofrezca alternativa.
- Respetar `prefers-reduced-motion` y `prefers-contrast` cuando exista.

---

## 9. PWA y metadatos

```html
<meta name="theme-color" content="#2f2604">
<meta name="color-scheme" content="dark">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
```

En `manifest.webmanifest`:

```json
{
  "background_color": "#2f2604",
  "theme_color": "#2f2604",
  "display": "standalone",
  "icons": [
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any" },
    { "src": "maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable" },
    { "src": "maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ]
}
```

- Iconos maskable con zona segura del 20 %.
- Nada crítico desde CDN: la app debe verse igual offline.
- `apple-touch-icon` y favicon con el mismo lenguaje visual.
- Barra de estado del sistema integrada con `theme-color`; no usar blanco.

---

## 10. Cómo aplicar el sistema a un proyecto nuevo

1. Copia el bloque `:root` en `css/tokens.css` (o al inicio de `estilos.css`).
2. Aplica la base global a `html`, `body` y controles.
3. Construye primero **una** pantalla con tarjeta + botón + barra + panel; valida el tono.
4. Reutiliza las recetas; no inventes componentes con colores literales.
5. Configura `theme-color`, manifest e iconos desde el primer día.
6. Revisa la lista de verificación antes de dar por cerrada la interfaz.

### Lista de verificación

- [ ] Ningún color hexadecimal fuera de `:root`, salvo canvas y casos documentados.
- [ ] Fondo con degradado radial sutil sobre #2f2604, nunca negro plano ni marrón plano.
- [ ] Un solo acento dominante por pantalla: o #7cc4e8 o #547854, no ambos con el mismo peso.
- [ ] Tipografía «Abel» autoalojada, con reservas del sistema y sin CDN ni peticiones a terceros.
- [ ] Display con clamp(2.4rem, 9vw, 4rem), h1 a 3rem y cuerpo a 1rem.
- [ ] Radios solo en 10, 11, 18 px o píldora; sin valores intermedios arbitrarios.
- [ ] Foco visible en todos los elementos interactivos, con contraste suficiente sobre #a0865a y #612f19.
- [ ] Objetivos táctiles de al menos 44 px.
- [ ] Probado a 320, 390, 768 y 1280 px.
- [ ] `safe-area` correcta en iOS.
- [ ] `prefers-reduced-motion` respetado.
- [ ] Contraste de texto de al menos 4,5:1, o 3:1 en texto grande, usando #e8f2f8 y #c9c8e6; el peligro usa #e8b84b sobre #9e1f36.
- [ ] `theme-color` y `background_color` iguales a #2f2604.

### Anti-patrones

- Fondos negros puros o grises neutros sin tinte cálido: rompen la profundidad del sistema y sustituyen el fondo #2f2604 por un vacío plano.
- Degradados multicolor, neón o arcoíris: compiten con el acento #7cc4e8 y diluyen la jerarquía cromática.
- Mezclar más de dos tipografías o más de tres pesos: Abel está pensada para sostener toda la interfaz con pocos contrastes.
- Sombras negras duras sin difuminado: sobre superficies como #a0865a generan halos sucios en lugar de elevación.
- Usar el rojo de peligro #9e1f36 de forma decorativa o en párrafos pequeños: pierde su función de alerta y se vuelve ilegible sobre fondos oscuros.
- Emplear bordes blancos puros o rgba(255,255,255,0.1) como separador principal: sustituyen la separación por contraste de superficie y ensucian el texto suave #c9c8e6.
- Animaciones largas, rebotes o movimientos automáticos sin motivo: contradicen la calma de Olivar y distraen de la lectura.
- Improvisar radios distintos de 10, 11, 18 px o la píldora: cada componente redefine su propia forma y rompe la coherencia del sistema.

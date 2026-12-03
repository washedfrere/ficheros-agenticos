# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En un sitio de contenido se verifica el esquema, el núcleo, el build, los enlaces y la accesibilidad; no se persigue el píxel exacto.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Esquema de contenido, núcleo y utilidades |
| Integración | Una minoría | `pruebas/e2e/` | Build, rutas, metadatos y accesibilidad |
| Humo | Opcional | Hosting de staging | Cabeceras, redirecciones y formularios |

La suite obligatoria es unidad + e2e. El humo se ejecuta antes de publicar.

## Qué se prueba

- El esquema de contenido: campos obligatorios, tipos, longitudes, etiquetas y borradores.
- Las funciones de `nucleo/`: fechas, slugs, metadatos, lectura de contenido.
- Las rutas: `getStaticPaths`, 404, redirecciones y canónicas.
- Los metadatos: título único, descripción, canonical, Open Graph y Twitter Card.
- El sitemap y el RSS: entradas publicadas, no borradores, URLs absolutas.
- Los enlaces internos y externos: sin 404, sin redirecciones inesperadas.
- La accesibilidad: axe sin violaciones críticas, foco visible, contraste.
- La lectura sin JavaScript y en móvil.
- Las cabeceras del hosting en staging: CSP, HSTS, `nosniff`.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- Los internals de Astro, Vite o el proveedor de hosting.
- El píxel exacto o la captura visual, salvo una referencia estable acordada.
- El texto completo de un artículo; se prueba el esquema y la ruta.
- La analítica real; se comprueba que no se carga antes del consentimiento.
- Detalles privados: se prueba la API pública, no la función auxiliar.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/nucleo/` | 90 % | 85 % |
| `src/content.config.ts` | 90 % | 85 % |
| `src/` completo | 80 % | 75 % |

Se excluyen páginas, layouts y componentes (se cubren con e2e), configuración y código generado. El umbral se configura en Vitest y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `it.each`.
- Determinista: sin red real, sin fecha real y sin aleatoriedad sin semilla.
- Aislada: cada prueba crea sus datos y no depende del orden.
- Limpieza después de cada prueba: mocks y ficheros temporales.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

## Nombres

- Ficheros `prueba_<modulo>.ts` en `pruebas/unidad/`.
- Ficheros `*.spec.ts` en `pruebas/e2e/` para Playwright.
- Funciones `prueba_<comportamiento>` o `test('<comportamiento>')` según el runner.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.

## Ejemplo

```ts
import { describe, expect, it } from 'vitest'

import { formatearFecha } from '@/nucleo/fechas'

describe('formatearFecha', () => {
  it('devuelve el formato largo en español', () => {
    expect(formatearFecha('2026-12-03')).toBe('3 de diciembre de 2026')
  })

  it('lanza un error con una fecha inválida', () => {
    expect(() => formatearFecha('no-es-fecha')).toThrow('fecha.invalida')
  })
})
```

## Contenido y esquema

- Se valida un artículo mínimo y uno completo; un campo desconocido o faltante falla.
- `borrador: true` no aparece en el build de producción.
- Un slug duplicado o una etiqueta repetida se detecta.
- La descripción respeta la longitud y no contiene HTML.
- `imagen_alt` es obligatorio si hay `imagen`.
- El build falla si el contenido no valida; la prueba lo comprueba.

## E2E y accesibilidad

```ts
import { test, expect } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'

test('la portada es accesible', async ({ page }) => {
  await page.goto('/')
  const resultado = await new AxeBuilder({ page }).analyze()
  expect(resultado.violations).toEqual([])
})
```

- Se prueban portada, un artículo, 404 y una ruta con imagen.
- Se comprueba título, canonical, Open Graph y `lang="es"`.
- Se navega con teclado y se comprueba el foco.
- Se lee con JavaScript desactivado.
- Se comprueba que no hay scroll horizontal a 320, 390, 768 y 1280 px.
- Los enlaces internos se recorren con un script de build; un 404 rompe la CI.

## Comandos

```bash
pnpm check
pnpm format:check
pnpm test
pnpm build
pnpm test:e2e
```

La CI ejecuta comprobación, formato, pruebas, build y e2e; un fallo bloquea la fusión.

## Protocolo ante un bug

1. Escribir una prueba que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa.
4. Dejar la prueba en el repositorio: es la documentación del fallo.

## Verificación

- [ ] El esquema de contenido y sus bordes tienen prueba.
- [ ] El núcleo y los metadatos tienen prueba.
- [ ] El build, sitemap, RSS y enlaces se comprueban.
- [ ] La accesibilidad y la lectura sin JavaScript tienen prueba e2e.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

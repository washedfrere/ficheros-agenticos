# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En una extensión se verifica el núcleo, la mensajería, el almacenamiento, la interfaz y el flujo real en un navegador; no se prueba la tienda ni la API interna del navegador.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Núcleo, mensajes, almacenamiento e interfaz con dobles |
| E2E | Una minoría | `pruebas/e2e/` | Extensión cargada, popup, content script y storage |
| Humo manual | Opcional | Firefox y tiendas | Instalación, permisos y revisión |

La suite obligatoria es unidad + e2e en Chromium. Firefox se prueba antes de publicar en su tienda.

## Qué se prueba

- El núcleo y sus bordes: cero, vacío, límite, `null`, duplicado.
- Los mensajes: tipo, payload válido, payload inválido, origen no permitido.
- El almacenamiento: guardar, leer, migrar, clave ausente y cuota.
- La interfaz: estados de carga, error y vacío; foco y teclado.
- El popup: se abre, lee opciones y guarda.
- El content script: se inyecta en el dominio permitido, no en otro, y usa Shadow DOM.
- El service worker: listeners registrados, respuesta a mensajes y ciclo de vida.
- Los permisos: el manifiesto declara solo los necesarios.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- Los internals de WXT, del navegador o de la tienda.
- La revisión de Chrome Web Store o Firefox AMO.
- El píxel exacto del popup; se prueba el comportamiento y la accesibilidad.
- La red real; se usan dobles o un servidor local controlado.
- Detalles privados: se prueba la API pública, no la función auxiliar.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/nucleo/` | 90 % | 85 % |
| `src/interfaz/` | 80 % | 75 % |
| `src/` completo | 80 % | 75 % |

Se excluyen `entrypoints/` (se cubren con e2e), configuración y código generado. El umbral se configura en `vitest.config.ts` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `it.each`.
- Determinista: sin red real, sin fecha real y sin aleatoriedad sin semilla.
- Aislada: cada prueba crea su estado y limpia el storage falso.
- Limpieza después de cada prueba: mocks, storage y ficheros temporales.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

## Nombres

- Ficheros `prueba_<modulo>.ts` en `pruebas/unidad/`.
- Ficheros `*.spec.ts` en `pruebas/e2e/`.
- Funciones `prueba_<comportamiento>` o `test('<comportamiento>')` según el runner.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.

## Ejemplo

```ts
import { describe, expect, it } from 'vitest'

import { validarMensaje } from '@/nucleo/mensajes'

describe('validarMensaje', () => {
  it('acepta un mensaje de guardado con payload válido', () => {
    const mensaje = { tipo: 'opciones:guardar', payload: { tema: 'oscuro' } }

    expect(validarMensaje(mensaje)).toEqual({ ok: true, datos: mensaje })
  })

  it('rechaza un tipo desconocido', () => {
    expect(validarMensaje({ tipo: 'otro:cosa', payload: {} })).toEqual({
      ok: false,
      codigo: 'mensaje.tipo_desconocido',
    })
  })
})
```

## Almacenamiento

- `@webext-core/fake-browser` simula `browser.storage` y `runtime`; se reinicia entre pruebas.
- Se prueba lectura de una clave ausente, escritura, migración de versión y error de cuota.
- Se comprueba que los componentes no llaman a `storage` directamente.
- Los datos guardados son JSON serializable y no contienen tokens.

## E2E con la extensión

```ts
import { test, expect, chromium } from '@playwright/test'
import path from 'node:path'

test('el popup guarda una opción', async () => {
  const ruta = path.resolve('.output/chrome-mv3')
  const contexto = await chromium.launchPersistentContext('', {
    channel: 'chromium',
    args: [`--disable-extensions-except=${ruta}`, `--load-extension=${ruta}`],
  })
  const worker = contexto.serviceWorkers()[0] ?? (await contexto.waitForEvent('serviceworker'))
  const id = new URL(worker.url()).host
  const pagina = await contexto.newPage()
  await pagina.goto(`chrome-extension://${id}/popup.html`)
  await expect(pagina.getByRole('button', { name: 'Guardar' })).toBeVisible()
  await contexto.close()
})
```

- Se construye la extensión antes de e2e (`pnpm build`); Playwright carga `.output/chrome-mv3`.
- Se prueba el popup, el content script en una página local con host permission y el storage.
- Se comprueba que el content script no se inyecta en un dominio no permitido.
- Se comprueba que la UI inyectada vive en Shadow DOM y no filtra estilos.
- Firefox se prueba manualmente con `about:debugging` y el paquete `.zip` antes de publicar.

## Comandos

```bash
pnpm check
pnpm lint
pnpm test
pnpm build
pnpm test:e2e
pnpm zip
```

La CI ejecuta comprobación, lint, unitarias, build y e2e; un fallo bloquea la fusión y la publicación.

## Protocolo ante un bug

1. Escribir una prueba que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa y el e2e.
4. Dejar la prueba en el repositorio: es la documentación del fallo.

## Verificación

- [ ] El núcleo, los mensajes y el almacenamiento tienen prueba.
- [ ] Los estados de la interfaz y el teclado tienen prueba.
- [ ] El manifiesto declara solo los permisos que se usan.
- [ ] El popup y el content script tienen e2e en Chromium.
- [ ] El content script no se inyecta fuera del dominio permitido y usa Shadow DOM.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Firefox se prueba manualmente antes de publicar.

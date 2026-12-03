# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. Se verifica al final y con criterios distintos a los del código de producción.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | Junto al fuente, `.prueba.ts` | Reglas, cálculos y validaciones |
| Integración | Una minoría | `pruebas/` | Fronteras: API, almacenamiento, DOM |
| Extremo a extremo | Máximo 3 flujos | `pruebas/e2e/` | El camino crítico del usuario |

## Qué se prueba

- Toda función exportada con lógica o ramas.
- Las reglas de dominio y sus bordes: cero, negativo, vacío, límite, `null`, duplicado.
- Los caminos de error: código, mensaje y efecto.
- Los contratos con servicios externos, simulados en la frontera.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- Los internals del framework ni la librería de turno.
- Los detalles privados: se prueba la API pública, no la función auxiliar.
- Píxeles o CSS exacto; para la interfaz se comprueba comportamiento y accesibilidad.
- Código generado, tipos y constantes sin lógica.
- Instantáneas grandes de marcado: se prefieren consultas por rol y texto.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/modulos/` | 90 % | 85 % |
| `src/comun/` | 90 % | 85 % |
| `src/` completo | 80 % | 75 % |

Se excluyen tipos, constantes, configuración, `main.ts` y código generado. El umbral se configura en Vitest y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por `it`; varias aserciones solo si describen el mismo comportamiento.
- Sin condicionales ni bucles dentro de un test; para tablas, `it.each`.
- Determinista: sin red real, sin reloj real y sin aleatoriedad sin semilla.
- Aislada: cada prueba crea su estado; ninguna depende del orden de ejecución.
- Limpieza después de cada prueba: DOM, temporizadores y mocks.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

Los constructores de datos viven en `pruebas/apoyo/constructores.ts` y parten de valores por defecto:

```ts
export function crearLinea(cambios: Partial<LineaPedido> = {}): LineaPedido {
  return { productoId: 'producto-1', precioCentimos: 1_000, cantidad: 1, ...cambios }
}
```

## Nombres

- `describe` con el nombre de la unidad: `describe('calcularTotal')`.
- `it` con comportamiento y condición: `it('devuelve 0 cuando la lista está vacía')`.
- Sin números ni nombres técnicos: `it('test 3')` es incorrecto.

## Ejemplo

```ts
import { describe, expect, it } from 'vitest'

import { calcularTotal } from './calcular-total'
import { crearLinea } from '../../../pruebas/apoyo/constructores'

describe('calcularTotal', () => {
  it('devuelve 0 cuando la lista está vacía', () => {
    expect(calcularTotal([])).toBe(0)
  })

  it('aplica el 10 % de descuento a partir de 100 €', () => {
    const lineas = [crearLinea({ precioCentimos: 10_000 })]

    const total = calcularTotal(lineas)

    expect(total).toBe(9_000)
  })
})
```

## Comandos

```bash
pnpm test            # una pasada, como en CI
pnpm test --watch    # desarrollo
pnpm coverage        # script de package.json; cobertura con umbral
```

La CI ejecuta `pnpm test` y `pnpm coverage`; un fallo de cualquiera bloquea la fusión.

## Protocolo ante un bug

1. Escribir una prueba que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa.
4. Dejar la prueba en el repositorio: es la documentación del fallo.

## Pruebas de interfaz

- Consultas por rol, etiqueta y texto visible; nunca por clase CSS ni por posición.
- Una prueba de extremo a extremo por flujo crítico: alta, compra o la acción principal del producto.
- Sin esperas arbitrarias (`sleep`); se espera por condición visible.
- La accesibilidad se comprueba con `axe` o revisión manual de foco y teclado.

## Verificación

- [ ] Las reglas de dominio y sus bordes tienen prueba.
- [ ] Los caminos de error tienen prueba.
- [ ] Cada bug corregido deja una prueba de regresión.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

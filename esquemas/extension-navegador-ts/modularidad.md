# Modularidad

Qué decide: cuándo un módulo es demasiado grande, cuándo una función hace demasiado y cuándo se divide. Es donde más se desvía un agente, así que los límites son números, no adjetivos.

## Límites

| Unidad | Mínimo | Máximo | Cómo se mide |
|---|---:|---:|---|
| Módulo | 40 | 250 líneas | Líneas totales, comentarios incluidos |
| Función o método | — | 40 líneas | De la firma a la llave de cierre |
| Parámetros | — | 4 | Posicionales y opcionales; un objeto cuenta como uno |
| Anidamiento | — | 3 niveles | `if`/`for`/`try`/`switch` dentro de una función |
| Complejidad ciclomática | — | 10 | Ramas + 1 (ESLint `complexity`) |
| Símbolos públicos | 1 | 5 | Exportaciones por módulo |
| `background.ts` | — | 250 líneas | Listeners y orquestación |
| `content.ts` | — | 250 líneas | Inyección y mensajería |
| `popup/main.ts` u `options/main.ts` | — | 150 líneas | Composición |
| `wxt.config.ts` | — | 120 líneas | Manifiesto y build |

El mínimo de 40 no obliga a rellenar: avisa de que un módulo diminuto suele ser un fragmento artificial. `wxt.config.ts`, configuración, código generado y fixtures están exentos del mínimo y sujetos al máximo.

## Una responsabilidad

Un módulo se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este módulo se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos módulos. Si el nombre es `gestor_extension`, `utilidades_popup` o `servicio_general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El módulo supera 250 líneas o 5 símbolos públicos.
- Hay dos motivos distintos para cambiarlo.
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- El background mezcla listeners de varios eventos sin relación.
- El content script inyecta UI y además habla con tres APIs distintas.
- El popup mezcla estado, mensajería y pintado en el mismo módulo.
- Para entender una parte hay que leer el fichero entero.

## No dividir cuando

- El módulo tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un módulo nuevo con una función de una línea y un único uso.
- Se crea una dependencia circular.
- Se duplican tipos, mensajes o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener.

## Funciones

- Una función, un nivel de abstracción: o valida, o transforma, o pinta, o envía; no las cuatro cosas.
- Máximo 4 parámetros. A partir de ahí, un objeto con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento (`procesar(mensaje, notificar)`): dos funciones o un parámetro con nombre.
- Sin `any`; los mensajes y el almacenamiento se tipan.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; el acceso a `browser` vive en `nucleo/almacenamiento.ts` y en los entrypoints.
- El nombre empieza por verbo: `validarMensaje`, `guardarOpciones`, `inyectarPanel`.
- El service worker no usa DOM; el content script no importa el popup; el núcleo no conoce `browser`.

## Excepciones

Solo para `wxt.config.ts`, configuración, código generado y fixtures. Se marcan en la cabecera:

```ts
// excepcion-modularidad: manifiesto generado por WXT, no editar a mano
```

Aun con excepción, ningún fichero supera 400 líneas.

## Ejemplo

Incorrecto: un `background.ts` de 300 líneas que escucha tres eventos, valida mensajes, guarda en storage, llama a una API y además inyecta un content script.

Correcto:

```text
src/
├─ entrypoints/background.ts        # listeners                 (~100 líneas)
├─ nucleo/mensajes.ts               # tipos y validación        (~80 líneas)
├─ nucleo/almacenamiento.ts         # storage tipado            (~70 líneas)
└─ nucleo/api.ts                    # cliente externo           (~90 líneas)
```

Función incorrecta: cinco parámetros, tres niveles y mezcla de validación con envío.

```ts
function procesar(mensaje: any, origen: string, activo: boolean, limite: number, fecha: Date) {
  if (activo) {
    for (const parte of mensaje.partes) {
      if (parte) {
        if (limite > 0) {
          void browser.runtime.sendMessage(parte)
        }
      }
    }
  }
}
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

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

- [ ] Ningún módulo supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada módulo se describe con una frase sin «y».
- [ ] Cada símbolo público pertenece a la misma responsabilidad.
- [ ] `background.ts` no usa DOM y `content.ts` no importa el popup.
- [ ] `wxt.config.ts` no supera 120 líneas.
- [ ] No hay dependencias circulares ni `any` en mensajes.

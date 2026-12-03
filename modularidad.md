# Modularidad

Qué decide: cuándo un fichero es demasiado grande, cuándo una función hace demasiado y cuándo se divide. Es donde más se desvía un agente, así que los límites son números, no adjetivos.

## Límites

| Unidad | Mínimo | Máximo | Cómo se mide |
|---|---:|---:|---|
| Fichero | 40 | 250 líneas | Líneas totales, comentarios incluidos |
| Función o método | — | 40 líneas | De la firma a la llave de cierre |
| Parámetros | — | 4 | Posicionales y opcionales; un objeto cuenta como uno |
| Anidamiento | — | 3 niveles | `if`/`for`/`while`/`try` dentro de una función |
| Complejidad ciclomática | — | 10 | Ramas + 1 (`complexity` de ESLint) |
| Exportaciones públicas | 1 | 5 | Por fichero, todas de la misma responsabilidad |

El mínimo de 40 líneas no obliga a rellenar: avisa de que un fichero diminuto suele ser un fragmento artificial. Los ficheros de solo tipos, constantes, entrada (`main.ts`, `index.ts`), configuración y código generado están exentos del mínimo y siguen sujetos al máximo.

## Una responsabilidad

Un fichero se describe con una frase sin «y», sin «o» y sin «gestión»:

> Este fichero se encarga de **\_\_\_**.

Si la frase necesita «y», hay dos responsabilidades y dos ficheros. Si el nombre es `gestor-tareas`, `utilidades-pedido` o `servicio-general`, la responsabilidad no está identificada.

## Dividir cuando

Cualquiera de estas condiciones es suficiente:

- El fichero supera 250 líneas o 5 exportaciones públicas.
- Hay dos motivos distintos para cambiarlo (dos equipos, dos fuentes de requisitos).
- El nombre necesita «y» o es genérico.
- Una función supera 40 líneas, 4 parámetros o 3 niveles de anidamiento.
- La prueba del fichero tiene `describe` de temas no relacionados.
- Para entender una parte hay que leer el fichero entero.

## No dividir cuando

- El fichero tiene menos de 40 líneas y una sola responsabilidad.
- La división solo mueve código: un fichero nuevo con una función de una línea y un único uso.
- Se crea una dependencia circular.
- Se duplican tipos, constantes o validaciones para separar.
- Se fragmenta un concepto que siempre cambia junto.

Dividir de más cuesta más que dividir de menos: cada frontera es un contrato que hay que mantener.

## Funciones

- Una función, un nivel de abstracción: o calcula, o lee, o escribe; no las tres cosas.
- Máximo 4 parámetros. A partir de ahí, un objeto con campos con nombre.
- Sin banderas booleanas que cambian el comportamiento (`crearTarea(datos, notificar)`): dos funciones (`crearTarea` y `crearTareaYNotificar`) o un parámetro con nombre.
- Salidas tempranas; el camino feliz queda a la izquierda y sin anidar.
- Puras por defecto; los efectos (red, disco, DOM) viven en los bordes del módulo.
- El nombre empieza por verbo: `calcularTotal`, `cargarTareas`, `validarPedido`.

## Excepciones

Solo para ficheros generados, configuración, datos de prueba y migraciones. Se marcan en la cabecera:

```ts
// excepcion-modularidad: migracion generada, no editar a mano
```

Aun con excepción, ningún fichero supera 400 líneas.

## Ejemplo

Incorrecto: `tareas.ts` con 320 líneas que valida, llama a la API, formatea fechas y pinta la lista.

Correcto:

```text
src/modulos/tareas/
├─ tarea.ts                # modelo y validación        (~90 líneas)
├─ tareas.api.ts           # llamadas HTTP              (~60 líneas)
├─ formato-tarea.ts        # presentación de una tarea  (~50 líneas)
└─ componentes/lista-tareas.ts
```

Función incorrecta: cinco parámetros, cuatro niveles y mezcla de cálculo con escritura en disco.

```ts
function procesar(a: string, b: number, c: boolean, d: string, e: Date) {
  if (c) {
    for (const x of a.split(',')) {
      if (x) {
        if (b > 0) {
          escribirEnDisco(x)
        }
      }
    }
  }
}
```

Función correcta: cálculo puro, una responsabilidad y un parámetro con nombre.

```ts
interface OpcionesProcesado {
  readonly texto: string
  readonly limite: number
}

function extraerElementos({ texto, limite }: OpcionesProcesado): string[] {
  return texto
    .split(',')
    .map((elemento) => elemento.trim())
    .filter((elemento) => elemento.length > 0)
    .slice(0, limite)
}
```

## Verificación

- [ ] Ningún fichero supera 250 líneas (400 con excepción marcada).
- [ ] Ninguna función supera 40 líneas, 4 parámetros ni 3 niveles.
- [ ] Cada fichero se describe con una frase sin «y».
- [ ] Cada exportación pública pertenece a la misma responsabilidad.
- [ ] No hay dependencias circulares.

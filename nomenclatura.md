# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el fichero; es la palanca principal de reconocimiento rápido al inspeccionar un proyecto.

## Idioma

- Identificadores, ficheros, carpetas y comentarios: **español**.
- APIs, frameworks y estándares conservan su nombre original: `fetch`, `Promise`, `requestAnimationFrame`, `AbortController`.
- Prohibido mezclar idiomas en un mismo identificador: `getTarea`, `tareaList` y `fetchTareas` son incorrectos.
- Sin tildes ni `ñ` en identificadores ni rutas: `anio`, `numero`, `senal`, `diseno`. En comentarios y documentación, ortografía completa.

## Ficheros y carpetas

- `kebab-case`, minúsculas, sin espacios: `lista-tareas.ts`, `formatear-fecha.ts`.
- Carpeta del módulo en plural; fichero que define el concepto, en singular: `modulos/tareas/tarea.ts`.
- Un sufijo significa una sola cosa:

| Sufijo | Contenido |
|---|---|
| `.tipos.ts` | Tipos e interfaces, sin lógica |
| `.constantes.ts` | Constantes compartidas |
| `.api.ts` | Adaptador HTTP del módulo |
| `.repositorio.ts` | Persistencia del módulo |
| `.prueba.ts` | Prueba unitaria |
| `.estilos.css` | Estilos del componente |
| `.integracion.prueba.ts` | Prueba de integración en `pruebas/` |

- No se combinan sufijos: `tarea.tipos-y-constantes.ts` es incorrecto; se separan.

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `camelCase`, sustantivo | `totalPedido` |
| Constante de módulo | `SCREAMING_SNAKE_CASE` | `MAX_LINEAS` |
| Función | `camelCase`, verbo | `calcularTotal` |
| Booleano | `es` / `hay` / `tiene` / `puede` | `esVisible`, `hayErrores` |
| Manejador de evento | `al` + evento | `alPulsarGuardar` |
| Tipo o interfaz | `PascalCase`, sin prefijo | `Tarea`, `OpcionesEnvio` |
| Clase | `PascalCase`, sustantivo | `RepositorioTareas` |
| Genérico | `T`, `K`, `V` | `Map<K, V>` |
| Clase CSS | `kebab-case` | `lista-tareas` |
| Token CSS | `--kebab-case` en español | `--texto-suave` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `html`, `css`, `json`, `uuid`. `usr`, `tmp`, `val`, `arr`, `obj`, `fn`, `cfg`, `btn` están prohibidas.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `noVisible`; `esValido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `cargarTareas`, no `hacerFetch`.
- Singular para un elemento, plural para una colección: `tarea` / `tareas`; `linea` / `lineas`.
- La unidad va en el nombre cuando no es obvia: `tiempoMs`, `tamanoBytes`, `precioCentimos`.
- Prefijos húngaros prohibidos: `ITarea`, `strNombre`, `arrLineas`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.

## Glosario

Se amplía con cada término de dominio que aparezca. Un término, una definición y su opuesto si lo tiene.

| Término | Definición |
|---|---|
| `linea` | Unidad mínima de un pedido: producto, cantidad e importe |
| `pedido` | Conjunto de líneas con un cliente y un estado |
| `tarea` | Trabajo con título, estado y fecha límite |

## Pruebas

- `describe` con el nombre de la unidad: `describe('calcularTotal')`.
- `it` con comportamiento y condición: `it('devuelve 0 cuando la lista está vacía')`.
- Sin nombres técnicos en el test: `it('aplica el descuento del 10 % a partir de 100 €')`, no `it('test 3')`.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `calcularTotalPedido` | `calcTot` | Abreviatura |
| `esVisible` | `visible` | Booleano sin prefijo |
| `Tarea` | `ITarea` | Prefijo húngaro |
| `tareas.api.ts` | `tareasAPI.ts` | Formato de fichero |
| `alPulsarGuardar` | `handleClick` | Idioma e intención |
| `precioCentimos` | `precio` | Unidad implícita |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Ficheros y carpetas en `kebab-case`, con el sufijo correcto.
- [ ] Booleanos con prefijo y en positivo; funciones con verbo.
- [ ] Tipos sin prefijo `I` ni sufijo `Impl`.
- [ ] Cada término de dominio nuevo está en el glosario.

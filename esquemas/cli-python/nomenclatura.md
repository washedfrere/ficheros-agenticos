# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; en una CLI, además, el nombre del comando y de sus opciones es parte del contrato con la persona que lo usa.

## Idioma

- Identificadores, módulos, comandos, opciones, docstrings y comentarios: **español**.
- Nombres de la biblioteca estándar y de plataformas conservan su forma original: `argparse`, `Path`, `stdout`, `stderr`, `TOML`, `JSON`.
- Prohibido mezclar idiomas en un mismo identificador: `get_ruta`, `ruta_list` y `fetch_datos` son incorrectos.
- Sin tildes ni `ñ` en identificadores, comandos ni rutas: `anio`, `numero`, `senal`, `diseno`. En documentación, ortografía completa.

## Ficheros y carpetas

- `snake_case`, minúsculas, sin espacios: `importar.py`, `formatear_fecha.py`.
- El paquete usa el nombre del producto en `snake_case`: `mi_cli/`.
- Un módulo por subcomando en `comandos/`: `comandos/importar.py`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `cli.py` | Parser, despacho, presentación y códigos de salida |
| `comandos/<comando>.py` | Un subcomando; orquesta dominio y adaptadores |
| `modelos.py` | `dataclass` y tipos de dominio o de entrada |
| `reglas.py` | Reglas puras del dominio |
| `adaptadores/<sistema>.py` | Ficheros, red, configuración o reloj |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |
| `conftest.py` | Fixtures de pytest; nombre de plataforma |

- No se combinan sufijos: `importar_modelos_y_reglas.py` es incorrecto; se separan.

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `snake_case`, sustantivo | `total_lineas` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_LINEAS` |
| Función | `snake_case`, verbo | `calcular_total` |
| Booleano | `es_` / `hay_` / `tiene_` / `puede_` | `es_visible`, `hay_errores` |
| Clase | `PascalCase`, sustantivo | `LectorCsv` |
| Tipo alias | `PascalCase` | `RutaEntrada` |
| Variable de entorno | `UPPER_SNAKE` con prefijo | `MI_CLI_ENTRADA` |
| Comando de consola | `kebab-case` | `mi-cli` |
| Subcomando | `kebab-case` o una palabra | `importar`, `exportar` |
| Opción larga | `--kebab-case`, en español | `--entrada`, `--silencio`, `--detallado` |
| Opción corta | `-` + una letra | `-e`, `-s` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `csv`, `json`, `http`, `utf`, `cli`, `ttl`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res` están prohibidas.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_valido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `cargar_lineas`, no `hacer_fetch`.
- Singular para un elemento, plural para una colección: `linea` / `lineas`; `fichero` / `ficheros`.
- La unidad va en el nombre cuando no es obvia: `tiempo_ms`, `tamano_bytes`, `precio_centimos`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_lineas`, `obj_pedido`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases, solo la primera letra del acrónimo: `LectorCsv`, `ClienteHttp`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.
- Los nombres de `argparse` (`ArgumentParser`, `Namespace`) se conservan en inglés porque son de la plataforma; el resto se escribe en español.

## Comandos y opciones

- El nombre del comando es el sustantivo del producto: `mi-cli`.
- Los subcomandos son verbos en infinitivo: `importar`, `exportar`, `validar`.
- Las opciones largas son sustantivos o adjetivos claros: `--entrada`, `--salida`, `--formato`, `--solo-errores`.
- Las opciones booleanas no llevan valor: `--silencio`, no `--silencio=true`.
- Las opciones reservadas de la plataforma se mantienen: `--help`, `--version`.
- Prohibido inventar `--no-*` si se puede formular en positivo; si se necesita, se documenta.
- Los argumentos posicionales son el objeto principal del comando; si hay más de dos, se convierten en opciones con nombre.
- Las claves del fichero de configuración usan `snake_case` y se corresponden con la opción larga: `solo_errores` ↔ `--solo-errores`.

## Glosario

| Término | Definición |
|---|---|
| `comando` | Ejecutable de consola que instala el paquete |
| `subcomando` | Acción del comando: `importar`, `exportar` |
| `opción` | Argumento con nombre: `--entrada` |
| `argumento` | Valor posicional obligatorio u opcional |
| `codigo_salida` | Número que devuelve el proceso al sistema |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de integración invocan el binario por su nombre instalado, no por una ruta interna.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `calcular_total_lineas` | `calc_tot` | Abreviatura |
| `es_visible` | `visible` | Booleano sin prefijo |
| `LectorCsv` | `CsvReaderImpl` | Sufijo y abreviatura |
| `--solo-errores` | `--onlyErrors` | Idioma y formato |
| `MI_CLI_ENTRADA` | `INPUT` | Prefijo y idioma |
| `importar.py` | `importarFichero.py` | Formato de módulo |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Módulos y carpetas en `snake_case`; comandos y opciones en `kebab-case`.
- [ ] Booleanos con prefijo y en positivo; funciones con verbo.
- [ ] Clases sin prefijo `I` ni sufijos `Impl`, `Manager` o `Helper`.
- [ ] Cada término de dominio nuevo está en el glosario.

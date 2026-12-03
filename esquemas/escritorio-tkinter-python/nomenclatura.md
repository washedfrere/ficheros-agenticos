# Nomenclatura

Qué decide: cómo se llama cada cosa. Un nombre debe decir qué es y para qué sirve sin abrir el módulo; en una interfaz, además, el nombre del widget y del callback es parte de la lectura del evento.

## Idioma

- Identificadores, módulos, textos de interfaz, docstrings y comentarios: **español**.
- Nombres de Tkinter, ttk y la biblioteca estándar conservan su forma original: `ttk.Button`, `StringVar`, `mainloop`, `after`, `Treeview`.
- Prohibido mezclar idiomas en un mismo identificador: `get_datos`, `ventana_main` y `fetch_tareas` son incorrectos.
- Sin tildes ni `ñ` en identificadores ni rutas: `anio`, `numero`, `senal`, `diseno`. En los textos visibles, ortografía completa.

## Ficheros y carpetas

- `snake_case`, minúsculas, sin espacios: `ventana.py`, `tabla_tareas.py`.
- El paquete usa el nombre del producto en `snake_case`: `mi_app/`.
- Una vista por pantalla o panel en `interfaz/vistas/`; un componente reutilizable en `interfaz/componentes/`.
- Un sufijo significa una sola cosa:

| Nombre | Contenido |
|---|---|
| `app.py` | Arranque, raíz Tk, tema y `mainloop` |
| `interfaz/ventana.py` | Composición de la ventana principal |
| `interfaz/vistas/<vista>.py` | Una pantalla o panel |
| `interfaz/componentes/<componente>.py` | Widget reutilizable |
| `interfaz/modelos_vista.py` | Estado de presentación, sin Tk |
| `interfaz/tareas.py` | Hilos y cola hacia el hilo de Tk |
| `interfaz/tema.py` | Binding de Olivar; copia del sistema visual |
| `prueba_<modulo>.py` | Pruebas del módulo, en `pruebas/` |
| `conftest.py` | Fixtures de pytest; nombre de plataforma |

- No se combinan sufijos: `ventana_y_tema.py` es incorrecto; se separan.

## Identificadores

| Elemento | Convención | Ejemplo |
|---|---|---|
| Variable | `snake_case`, sustantivo | `total_tareas` |
| Constante de módulo | `UPPER_SNAKE_CASE` | `MAX_FILAS` |
| Función | `snake_case`, verbo | `calcular_total` |
| Booleano | `es_` / `hay_` / `tiene_` / `puede_` | `es_visible`, `hay_errores` |
| Clase | `PascalCase`, sustantivo | `VentanaPrincipal` |
| Widget | `snake_case`, tipo al final | `boton_guardar`, `tabla_tareas` |
| Variable de Tk | `snake_case` + `_var` | `nombre_var`, `fila_var` |
| Callback | `al_` + evento | `al_pulsar_guardar` |
| Estilo ttk | `<Rol>.T<Widget>` | `Principal.TButton`, `Titulo.TLabel` |
| Variable de entorno | `UPPER_SNAKE` con prefijo | `MI_APP_RUTA` |

## Reglas

- Sin abreviaturas salvo esta lista: `id`, `url`, `api`, `json`, `ttk`, `tk`, `dpi`. `usr`, `tmp`, `val`, `obj`, `fn`, `cfg`, `res`, `btn` están prohibidas; se escribe `boton`.
- Sin nombres vacíos: `data`, `info`, `cosa`, `aux`, `temp`, `resultado`. Si existe un nombre concreto, se usa.
- Booleanos en positivo: `oculto`, no `no_visible`; `es_valido`, no `invalido` como booleano.
- Las funciones se nombran por lo que devuelven o hacen, no por cómo: `cargar_tareas`, no `hacer_fetch`.
- Singular para un elemento, plural para una colección: `tarea` / `tareas`; `fila` / `filas`.
- La unidad va en el nombre cuando no es obvia: `tiempo_ms`, `tamano_bytes`, `precio_centimos`.
- Prefijos húngaros prohibidos: `str_nombre`, `lista_tareas`, `obj_tarea`. Sufijos `Impl`, `Manager`, `Helper` también.
- Longitud entre 2 y 4 palabras y menos de 32 caracteres en variables, funciones y clases. Los nombres de prueba pueden ser más largos.
- En clases, solo la primera letra del acrónimo: `VentanaTtk`, `ClienteHttp`. En constantes, todas: `URL_BASE`.
- Mismo concepto, mismo nombre en todo el proyecto. Se registra en el glosario.
- Los nombres de la API de Tkinter se conservan en inglés; los del proyecto, en español.

## Interfaz y estilos

- Los textos visibles van en español, en caja de frase y sin punto final en botones: «Guardar», «Cancelar», «Añadir tarea».
- Los botones empiezan por verbo; las etiquetas, por sustantivo: «Nombre», «Fecha límite».
- Los callbacks se llaman `al_<evento>`: `al_pulsar_guardar`, `al_cerrar`, `al_seleccionar_fila`.
- Los estilos ttk se nombran `<Rol>.T<Widget>`: `Principal.TButton`, `Peligro.TButton`, `Titulo.TLabel`, `Panel.TFrame`.
- Un estilo nuevo se añade a `tema.py` y a su README; no se usa un color literal en un widget.
- Las claves de `PALETA` son los nombres de los tokens de Olivar en español: `fondo`, `acento`, `peligro_fondo`.

## Glosario

| Término | Definición |
|---|---|
| `ventana` | Raíz o `Toplevel` que contiene una pantalla |
| `vista` | Composición de widgets para una pantalla o panel |
| `componente` | Widget reutilizable con su propio estado mínimo |
| `modelo_vista` | Datos preparados para pintar; sin reglas de negocio |
| `callback` | Función que Tkinter invoca ante un evento |

## Pruebas

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin nombres técnicos: `prueba_3` es incorrecto.
- Las pruebas de interfaz marcan `@pytest.mark.ui` y no dependen del orden.

## Ejemplos

| Correcto | Incorrecto | Motivo |
|---|---|---|
| `boton_guardar` | `btnGuardar` | Idioma y formato |
| `VentanaPrincipal` | `MainWindow` | Idioma |
| `al_pulsar_guardar` | `onClick` | Idioma e intención |
| `Principal.TButton` | `botonPrincipal` | Convención ttk |
| `nombre_var` | `nombre` | Variable de Tk sin sufijo |
| `tabla_tareas` | `tv1` | Abreviatura |

## Verificación

- [ ] Nombres en español, sin mezclar idiomas ni abreviaturas fuera de la lista.
- [ ] Módulos y carpetas en `snake_case`; callbacks con `al_`.
- [ ] Booleanos con prefijo y en positivo; funciones con verbo.
- [ ] Clases sin prefijo `I` ni sufijos `Impl`, `Manager` o `Helper`.
- [ ] Los estilos ttk siguen `<Rol>.T<Widget>` y están en `tema.py`.
- [ ] Cada término de dominio nuevo está en el glosario.

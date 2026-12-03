# Comentarios

Qué decide: qué se documenta, dónde y qué no se comenta. El código explica la mecánica; los comentarios explican decisiones. En un bot, además, el docstring del handler describe el comando y su efecto.

## Cabecera de módulo

Todo módulo Python empieza con este docstring. Es obligatorio, también en módulos de modelos y de configuración; solo se omiten los generados.

```python
"""Qué: alta de un usuario desde el comando /start.
Responsabilidad: validar el mensaje, llamar al caso de uso y responder al chat.
Depende de: caso de uso de alta y textos; no accede a SQLite directamente.
Notas: el update_id se registra antes de ejecutar el caso de uso.
"""
```

Cuatro campos, en este orden y con estos nombres:

| Campo | Contenido |
|---|---|
| `Qué:` | Una frase con el resultado que produce el módulo |
| `Responsabilidad:` | Qué incluye y, si hay duda, qué no incluye |
| `Depende de:` | Modelos, módulos o servicios externos; `ninguna` si no hay |
| `Notas:` | Invariantes, supuestos, decisiones no obvias o `ninguna` |

`__init__.py` puede llevar solo `Qué:` y `Responsabilidad:` si no tiene lógica.

## Funciones y clases públicas

Toda función o clase pública lleva docstring. Las privadas solo cuando su lógica no se lee en diez segundos.

```python
async def manejar_start(update: Update, contexto: ContextTypes.DEFAULT_TYPE) -> None:
    """Registra al usuario si es nuevo y muestra la ayuda inicial.

    Args:
        update: Update de Telegram; debe traer mensaje y usuario.
        contexto: Contexto de PTB con la configuración y los datos del bot.

    Raises:
        ErrorDeDominio: Si el usuario no se puede registrar.
    """
```

- La primera línea es una frase completa con punto, en imperativo impersonal: «Registra…», «Devuelve…».
- `Args`, `Returns` y `Raises` solo cuando el nombre o el tipo no bastan; `Raises` siempre que haya error propio.
- Sin docstring en funciones triviales (`es_admin`, `texto_bienvenida`) ni en las que el nombre ya lo dice todo.
- El docstring no repite los tipos: el tipo ya está en la firma.
- En un handler, el docstring dice qué evento atiende y qué efecto tiene; no describe el flujo interno.

## Comentarios funcionales

Explican **por qué**, no **qué**. Una línea, encima del código afectado, con `#` y un espacio.

```python
# Telegram reintenta un update si no se confirma a tiempo; el update_id evita duplicar el alta.
await repositorio.registrar_actualizacion(update.update_id)
```

- Máximo una línea de 100 caracteres. Si hace falta más, el código necesita un nombre mejor o una función.
- Se escriben en presente y en impersonal: «Se registra…», no «yo registro…».
- Se actualizan en el mismo commit que el código. Un comentario desfasado es un error.
- En el bot, se comenta el motivo de un `asyncio.to_thread`, de un estado de conversación o de un reintento; no se comenta cada `reply_text`.

## Qué no se comenta

- Código obvio: `# incrementa el contador` sobre `contador += 1`.
- Código comentado. Git es el archivo; si hace falta recuperarlo, está en el historial.
- Autoría, fechas y changelog. Eso es `git log`.
- Separadores decorativos: `# ===== SECCIÓN =====`, `# *****`.
- El tipo repetido en prosa: `# str con el nombre`.
- Números de ticket sueltos. Se enlaza el issue en el PR, no en el código.

## TODO y FIXME

Formato obligatorio, con responsable, fecha e issue:

```python
# TODO(dfroi, 2026-12-31, #123): sustituir por la API definitiva de precios.
```

Sin responsable o sin issue, no se acepta. Un `TODO` sin fecha se revisa en el siguiente *pull request*.

## Idioma y estilo

- Español, frase completa, punto final en los bloques y en las cabeceras.
- Sin emojis, sin mayúsculas sostenidas, sin signos de exclamación.
- Una idea por comentario; sin párrafos dentro de una función.
- Los términos técnicos en su idioma original, sin traducir a medias: `update`, `callback`, `webhook`, `timeout`.

## Ficheros generados

```python
# generado por generar_textos; no editar a mano.
```

La cabecera de cuatro campos no aplica, pero el aviso es obligatorio y el fichero queda excluido de lint.

## Ejemplo

Incorrecto:

```python
# suma los precios
total = sum(linea.precio * linea.cantidad for linea in lineas)
# total_con_iva = total * 1.21
```

Dos problemas: el comentario repite el código y hay código muerto comentado.

Correcto:

```python
# Se calcula sin IVA: el impuesto se aplica en el límite de la API para no duplicarlo.
total = sum(linea.precio * linea.cantidad for linea in lineas)
```

## Verificación

- [ ] Todo módulo tiene la cabecera de cuatro campos.
- [ ] Toda función o clase pública tiene docstring con resumen y errores.
- [ ] Los handlers documentan el evento y su efecto.
- [ ] Los comentarios explican por qué, no qué.
- [ ] No hay código comentado, separadores decorativos ni autoría.
- [ ] Los `TODO` tienen responsable, fecha e issue.

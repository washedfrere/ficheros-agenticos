# Comentarios

Qué decide: qué se documenta, dónde y qué no se comenta. El código explica la mecánica; los comentarios explican decisiones. En MCP, el docstring de una tool es la descripción que ve el modelo y forma parte del contrato.

## Cabecera de módulo

Todo módulo Python empieza con este docstring. Es obligatorio, también en módulos de herramientas y de configuración; solo se omiten los generados.

```python
"""Qué: tools de pedidos expuestas por MCP.
Responsabilidad: crear, listar y cancelar pedidos con esquema tipado.
Depende de: casos de uso y modelos; no ejecuta SQL ni HTTP.
Notas: las tools de escritura se marcan como no idempotentes.
"""
```

Cuatro campos, en este orden y con estos nombres:

| Campo | Contenido |
|---|---|
| `Qué:` | Una frase con el resultado que produce el módulo |
| `Responsabilidad:` | Qué incluye y, si hay duda, qué no incluye |
| `Depende de:` | Tipos, módulos o servicios externos; `ninguna` si no hay |
| `Notas:` | Invariantes, supuestos, decisiones no obvias o `ninguna` |

## Funciones, tools y recursos públicos

Toda tool, resource y prompt lleva docstring. Las funciones internas solo cuando su lógica no se lee en diez segundos.

```python
@mcp.tool()
async def crear_pedido(entrada: PedidoEntrada) -> PedidoSalida:
    """Crea un pedido y devuelve su identificador.

    Args:
        entrada: Cliente, líneas y fecha de entrega; se valida antes de guardar.

    Returns:
        Pedido creado con `pedido_id` y `total_centimos`.

    Raises:
        ErrorDeDominio: Si el cliente no existe o una línea es inválida.
    """
```

- La primera línea es una frase completa con punto, en imperativo impersonal: «Crea…», «Devuelve…».
- La descripción de la tool dice qué hace, qué devuelve y qué efectos tiene; el modelo la lee.
- `Args`, `Returns` y `Raises` solo cuando el nombre o el tipo no bastan; `Raises` siempre que haya error propio.
- Sin docstring en funciones internas triviales ni en las que el nombre ya lo dice todo.
- El docstring no repite los tipos: el tipo ya está en la firma.
- Una tool de lectura lo dice; una de escritura, también; una destructiva, con más motivo.

## Comentarios funcionales

Explican **por qué**, no **qué**. Una línea, encima del código afectado, con `#` y un espacio.

```python
# stdout es el protocolo en stdio: cualquier log va a stderr para no corromper el JSON-RPC.
registro.info("tool.crear_pedido", pedido_id=pedido.id)
```

- Máximo una línea de 100 caracteres. Si hace falta más, el código necesita un nombre mejor o una función.
- Se escriben en presente y en impersonal: «Se valida…», no «yo valido…».
- Se actualizan en el mismo commit que el código. Un comentario desfasado es un error.
- En MCP, se comenta el motivo de una anotación, de un límite o de un transporte; no se comenta cada `return`.

## Qué no se comenta

- Código obvio: `# incrementa el contador` sobre `contador += 1`.
- Código comentado. Git es el archivo; si hace falta recuperarlo, está en el historial.
- Autoría, fechas y changelog. Eso es `git log`.
- Separadores decorativos: `# ===== SECCIÓN =====`.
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
- Los términos técnicos en su idioma original, sin traducir a medias: `tool`, `resource`, `prompt`, `stdio`, `JSON-RPC`.

## Ficheros generados

```python
# generado por exportar_esquema; no editar a mano.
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
- [ ] Toda tool, resource y prompt tiene docstring con resumen y errores.
- [ ] La descripción de la tool dice qué devuelve y qué efectos tiene.
- [ ] Los comentarios explican por qué, no qué.
- [ ] No hay código comentado, separadores decorativos ni autoría.
- [ ] Los `TODO` tienen responsable, fecha e issue.

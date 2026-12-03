# Comentarios

Qué decide: qué se documenta, dónde y qué no se comenta. El código explica la mecánica; los comentarios explican decisiones. En una librería, el docstring de la API pública es la documentación que ve quien la usa y forma parte del contrato.

## Cabecera de módulo

Todo módulo Python empieza con este docstring. Es obligatorio, también en módulos de tipos y de configuración; solo se omiten los generados.

```python
"""Qué: formateo de fechas en español.
Responsabilidad: convertir fechas ISO a texto legible y validar el rango.
Depende de: tipos públicos y zona UTC; no accede a red ni a ficheros.
Notas: no se aceptan fechas naive; se exige zona o se asume UTC.
"""
```

Cuatro campos, en este orden y con estos nombres:

| Campo | Contenido |
|---|---|
| `Qué:` | Una frase con el resultado que produce el módulo |
| `Responsabilidad:` | Qué incluye y, si hay duda, qué no incluye |
| `Depende de:` | Tipos, módulos o servicios externos; `ninguna` si no hay |
| `Notas:` | Invariantes, supuestos, decisiones no obvias o `ninguna` |

## Funciones y clases públicas

Toda función o clase pública lleva docstring. Las privadas solo cuando su lógica no se lee en diez segundos.

```python
def calcular_total(lineas: Sequence[Linea]) -> int:
    """Calcula el total de un pedido aplicando los descuentos vigentes.

    Args:
        lineas: Líneas del pedido; nunca vacío.

    Returns:
        Total en céntimos, redondeado al entero más cercano.

    Raises:
        ErrorDeRango: Si alguna línea tiene cantidad negativa.

    Examples:
        >>> calcular_total([Linea(precio_centimos=1_000, cantidad=1)])
        1000
    """
```

- La primera línea es una frase completa con punto, en imperativo impersonal: «Calcula…», «Devuelve…».
- `Args`, `Returns` y `Raises` solo cuando el nombre o el tipo no bastan; `Raises` siempre que haya error propio.
- `Examples` con `>>>` cuando el ejemplo se puede ejecutar; si no, se marca como ilustrativo.
- Sin docstring en funciones privadas triviales (`_es_vacio`) ni en las que el nombre ya lo dice todo.
- El docstring no repite los tipos: el tipo ya está en la firma.
- Todo nombre de `__all__` tiene docstring; la documentación de API se genera desde ahí.

## Comentarios funcionales

Explican **por qué**, no **qué**. Una línea, encima del código afectado, con `#` y un espacio.

```python
# Se redondea una sola vez al final para no acumular error en cada línea.
total = round(sum(linea.importe for linea in lineas))
```

- Máximo una línea de 100 caracteres. Si hace falta más, el código necesita un nombre mejor o una función.
- Se escriben en presente y en impersonal: «Se redondea…», no «yo redondeo…».
- Se actualizan en el mismo commit que el código. Un comentario desfasado es un error.
- En la librería, se comenta el motivo de una importación diferida, de una compatibilidad o de una decisión de redondeo.

## Qué no se comenta

- Código obvio: `# incrementa el contador` sobre `contador += 1`.
- Código comentado. Git es el archivo; si hace falta recuperarlo, está en el historial.
- Autoría, fechas y changelog. Eso es `git log` y `CHANGELOG.md`.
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
- Los términos técnicos en su idioma original, sin traducir a medias: `wheel`, `extra`, `semver`, `deprecated`.

## Ficheros generados

```python
# generado por generar_tipos; no editar a mano.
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
- [ ] Todo nombre de `__all__` está documentado.
- [ ] Los comentarios explican por qué, no qué.
- [ ] No hay código comentado, separadores decorativos ni autoría.
- [ ] Los `TODO` tienen responsable, fecha e issue.

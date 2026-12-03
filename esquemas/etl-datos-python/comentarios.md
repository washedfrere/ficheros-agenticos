# Comentarios

Qué decide: qué se documenta, dónde y qué no se comenta. El código explica la mecánica; los comentarios explican decisiones. En un pipeline, el comentario que justifica una conversión o una partición evita que el siguiente cambio rompa la idempotencia.

## Cabecera de módulo

Todo módulo Python empieza con este docstring. Es obligatorio, también en módulos de contratos y de configuración; solo se omiten los generados.

```python
"""Qué: limpieza de la tabla de pedidos.
Responsabilidad: normalizar tipos, descartar filas sin clave y marcar duplicados.
Depende de: contrato de pedidos y tipos; no lee ni escribe Parquet.
Notas: la clave es pedido_id; los importes se normalizan a céntimos.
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
def calcular_total(lineas: Sequence[Linea]) -> int:
    """Calcula el total de un pedido aplicando los descuentos vigentes.

    Args:
        lineas: Líneas del pedido; nunca vacío.

    Returns:
        Total en céntimos, redondeado al entero más cercano.

    Raises:
        ErrorDeContrato: Si alguna línea tiene cantidad negativa.
    """
```

- La primera línea es una frase completa con punto, en imperativo impersonal: «Calcula…», «Normaliza…».
- `Args`, `Returns` y `Raises` solo cuando el nombre o el tipo no bastan; `Raises` siempre que haya error propio.
- Sin docstring en funciones triviales (`a_centimos`, `es_vacio`) ni en las que el nombre ya lo dice todo.
- El docstring no repite los tipos: el tipo ya está en la firma.
- En una transformación, el docstring dice qué entra y qué sale, y si es pura.

## Comentarios funcionales

Explican **por qué**, no **qué**. Una línea, encima del código afectado, con `#` y un espacio.

```python
# Se fuerza UTC antes de particionar: la fuente entrega fechas locales y la partición debe ser estable.
pedidos["fecha_alta"] = pd.to_datetime(pedidos["fecha_alta"], utc=True)
```

- Máximo una línea de 100 caracteres. Si hace falta más, el código necesita un nombre mejor o una función.
- Se escriben en presente y en impersonal: «Se normaliza…», no «yo normalizo…».
- Se actualizan en el mismo commit que el código. Un comentario desfasado es un error.
- En datos, se comenta el motivo de una conversión, de un `drop_duplicates` o de una partición; no se comenta cada `rename`.

## Qué no se comenta

- Código obvio: `# suma los importes` sobre `sum(importes)`.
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
- Los términos técnicos en su idioma original, sin traducir a medias: `join`, `cast`, `partition`, `schema`.

## Ficheros generados

```python
# generado por generar_contratos; no editar a mano.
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
- [ ] Las transformaciones documentan entrada, salida y pureza.
- [ ] Los comentarios explican por qué, no qué.
- [ ] No hay código comentado, separadores decorativos ni autoría.
- [ ] Los `TODO` tienen responsable, fecha e issue.

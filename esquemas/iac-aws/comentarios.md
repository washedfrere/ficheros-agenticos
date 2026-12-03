# Comentarios

Qué decide: qué se documenta, dónde y qué no se comenta. El código explica la mecánica; los comentarios explican decisiones. En CDK, el comentario que justifica una política o una retención evita que el siguiente cambio borre datos o abra permisos.

## Cabecera de módulo

Todo módulo Python empieza con este docstring. Es obligatorio, también en stacks y constructos; solo se omiten los generados.

```python
"""Qué: constructo de almacén de datos con buckets y ciclo de vida.
Responsabilidad: crear buckets cifrados y aplicar retención por entorno.
Depende de: aws-cdk-lib y las props del entorno; no conoce stacks.
Notas: los buckets de datos usan RETAIN; el de logs usa DESTROY en dev.
"""
```

Cuatro campos, en este orden y con estos nombres:

| Campo | Contenido |
|---|---|
| `Qué:` | Una frase con el resultado que produce el módulo |
| `Responsabilidad:` | Qué incluye y, si hay duda, qué no incluye |
| `Depende de:` | Constructos, props o servicios; `ninguna` si no hay |
| `Notas:` | Invariantes, supuestos, decisiones no obvias o `ninguna` |

## Clases y props públicas

Todo constructo y sus props llevan docstring. Las funciones internas solo cuando su lógica no se lee en diez segundos.

```python
class AlmacenDatos(Construct):
    """Crea los buckets de datos y logs con cifrado y retención.

    Args:
        scope: Ámbito del constructo.
        id: ID estable del constructo.
        props: Nombres, entorno y política de retención.
    """
```

- La primera línea es una frase completa con punto, en imperativo impersonal: «Crea…», «Aplica…».
- Las props documentan cada campo y su valor por defecto.
- `Args` solo cuando el nombre o el tipo no bastan.
- Sin docstring en funciones triviales ni en las que el nombre ya lo dice todo.
- El docstring no repite los tipos: el tipo ya está en la firma.

## Comentarios funcionales

Explican **por qué**, no **qué**. Una línea, encima del código afectado, con `#` y un espacio.

```python
# RETAIN evita borrar datos de producción si el stack se elimina por error.
removal_policy=RemovalPolicy.RETAIN
```

- Máximo una línea de 100 caracteres. Si hace falta más, el código necesita un nombre mejor o una función.
- Se escriben en presente y en impersonal: «Se aplica…», no «yo aplico…».
- Se actualizan en el mismo commit que el código. Un comentario desfasado es un error.
- En CDK, se comenta el motivo de una política IAM, de una retención, de un `CfnResource` crudo o de un ID estable; no se comenta cada `Bucket`.

## Qué no se comenta

- Código obvio: `# crea el bucket` sobre `Bucket(...)`.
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
- Los términos técnicos en su idioma original, sin traducir a medias: `stack`, `construct`, `drift`, `bootstrap`.

## Ficheros generados

```python
# generado por cdk synth; no editar a mano.
```

La cabecera de cuatro campos no aplica, pero el aviso es obligatorio y el fichero queda excluido de lint.

## Ejemplo

Incorrecto:

```python
# crea el bucket
bucket = s3.Bucket(self, "Bucket")
# bucket.add_lifecycle_rule(expiration=Duration.days(30))
```

Dos problemas: el comentario repite el código y hay código muerto comentado.

Correcto:

```python
# Los logs caducan a los 30 días; los datos de negocio se retienen.
bucket = s3.Bucket(self, "BucketLogs", lifecycle_rules=[...])
```

## Verificación

- [ ] Todo módulo tiene la cabecera de cuatro campos.
- [ ] Todo constructo y sus props tienen docstring.
- [ ] Las políticas, retenciones e IDs estables están justificados.
- [ ] Los comentarios explican por qué, no qué.
- [ ] No hay código comentado, separadores decorativos ni autoría.
- [ ] Los `TODO` tienen responsable, fecha e issue.

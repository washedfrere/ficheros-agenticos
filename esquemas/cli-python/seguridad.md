# Seguridad

Qué decide: cómo se tratan las rutas, los ficheros, los secretos y los datos personales. Una CLI se ejecuta con los permisos de la persona que la usa; un fallo aquí puede sobrescribir ficheros o filtrar credenciales. Cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Ayuda, versión, catálogo | Sin restricción |
| Interno | Rutas locales, configuración no sensible | No se publica; acceso del usuario |
| Personal | Correo, teléfono, nombre, IP, historial | Minimizar, no registrar y definir retención |
| Sensible | Credenciales, tokens, claves, datos de salud o pago | Nunca en argumentos, logs ni ficheros legibles por terceros |

Ante la duda, se trata como sensible.

## Principios

1. **Minimizar:** solo se lee y se guarda lo necesario para el comando.
2. **No exponer:** nada sensible en `argv`, `stdout`, `stderr`, historial de shell ni nombres de fichero.
3. **No confiar en la entrada:** rutas, nombres y contenidos se validan antes de usarlos.
4. **No destruir:** no se sobrescribe sin `--forzar`; las escrituras son atómicas.
5. **Caducar:** los datos temporales se borran al terminar; los persistentes tienen retención.

## Rutas y ficheros

- Toda ruta se maneja con `pathlib.Path` y se resuelve con `.resolve()` antes de comparar o escribir.
- Si el comando acepta un nombre relativo, se comprueba que el destino sigue dentro del directorio permitido; si no, se rechaza con `ErrorDeDominio`.
- Prohibido `shell=True` en `subprocess`; los argumentos se pasan como lista.
- Las escrituras se hacen en un fichero temporal del mismo directorio y se renombran al final (`os.replace`), para no dejar el destino a medias.
- No se siguen enlaces simbólicos al escribir salvo que el comando lo declare con `--seguir-enlaces`.
- Los ficheros con datos personales o credenciales se crean con permisos `0600`; los directorios, `0700`.
- Los temporales se crean con `tempfile` y se limpian en un `finally`.
- No se borran directorios completos sin una confirmación explícita (`--forzar` no basta para `rm -rf`).

## Secretos y configuración

- Los secretos se leen de variables de entorno o del gestor de secretos del sistema; nunca de `argv`, porque quedan en el historial.
- El fichero de configuración vive en `$XDG_CONFIG_HOME/<comando>/config.toml` (o `~/.config/...`; en Windows, `%APPDATA%\<comando>\config.toml`) con permisos `0600`.
- En Windows no hay permisos POSIX: se usan las ACL del perfil y se evita escribir en rutas compartidas o sincronizadas.
- `.env.example` se versiona con nombres y valores inocuos; `.env` está ignorado y no se lee si no se pide explícitamente.
- No se imprimen secretos en `--detallado`, en mensajes de error ni en `--json`.
- Si un secreto se ha commiteado, se considera comprometido: se rota y se revisan los accesos.

## Datos personales

- Solo se leen los campos necesarios; los ficheros completos no se cargan en memoria si el comando puede procesar por líneas.
- No se registran correos, teléfonos, nombres ni cuerpos de fichero; se registra el recuento y el identificador del proceso.
- Los datos temporales se borran al terminar; los persistentes tienen plazo y el comando ofrece `--limpiar` o equivalente.
- Los informes de error no incluyen la línea completa si puede contener datos personales.

## Registro y errores

- `stderr` puede contener diagnóstico; nunca secretos ni datos personales.
- `stdout` solo lleva el resultado solicitado; en `--json`, un objeto válido.
- Los errores de uso los emite `argparse` con código `2`; los de negocio, con `1`; las interrupciones, con `130`.
- Una traza solo se muestra con `--detallado`; por defecto, mensaje claro y código.

## Ejemplo ligero: exportar un informe

El comando recibe `--salida` y `--entrada`. No debe escribir fuera del directorio de salida ni sobrescribir sin permiso.

Incorrecto:

```python
def exportar(entrada: str, salida: str) -> None:
    datos = Path(entrada).read_text()
    Path(salida).write_text(datos)
```

Correcto:

```python
def exportar(entrada: Path, salida: Path, forzar: bool) -> None:
    """Exporta un informe de forma atómica y sin salir del directorio permitido."""
    destino = salida.resolve()
    if destino.exists() and not forzar:
        raise ErrorDeDominio("salida.existe", "El fichero de salida ya existe.")
    contenido = entrada.resolve().read_text(encoding="utf-8")
    escribir_atomico(destino, contenido)
```

| Mal | Bien |
|---|---|
| `--token` en `argv` | Variable de entorno o gestor de secretos |
| `shell=True` con una ruta del usuario | Lista de argumentos sin shell |
| `Path(salida).write_text(...)` directo | Escritura temporal y `os.replace` |
| Registrar el contenido leído | Registrar recuento y ruta |
| `chmod 0644` para un fichero con datos | `0600` |
| `--forzar` para todo | Confirmación explícita y copia previa |

## Incidentes

1. Contener: revocar el token o detener la distribución del binario.
2. Rotar: emitir credenciales nuevas y comprobar que las antiguas no funcionan.
3. Evaluar: qué ficheros, qué datos y durante cuánto tiempo.
4. Notificar según la normativa aplicable.
5. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] Las rutas se resuelven y se comprueban antes de leer o escribir.
- [ ] No hay `shell=True` ni secretos en `argv`.
- [ ] Las escrituras son atómicas y respetan `--forzar`.
- [ ] Los ficheros sensibles se crean con permisos `0600`.
- [ ] Los logs no contienen secretos ni datos personales.
- [ ] Los temporales se limpian y la retención está definida.
- [ ] Los errores no revelan rutas o datos internos más allá de lo necesario.

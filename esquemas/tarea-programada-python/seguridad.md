# Seguridad

Qué decide: cómo se protegen los secretos, qué datos toca la tarea y qué acciones destructivas puede ejecutar sin supervisión. Una tarea programada corre sola; un error se repite cada día hasta que alguien lo ve. Cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Configuración no sensible, logs agregados | Sin restricción |
| Interno | Rutas, claves de ejecución, identificadores de lote | No se publica; acceso del equipo |
| Personal | Correo, teléfono, nombre, IP, historial | Minimizar, no registrar y definir retención |
| Sensible | Credenciales, tokens, claves de API, datos de pago o salud | Nunca en el repositorio, logs ni alertas |

Ante la duda, se trata como sensible.

## Principios

1. **Minimizar:** solo se leen y escriben los datos necesarios para la ventana.
2. **No exponer:** secretos y datos personales no aparecen en logs, alertas ni nombres de fichero.
3. **No confiar en la entrada:** APIs, ficheros y variables se validan antes de usarlos.
4. **No destruir sin red:** las acciones irreversibles tienen guardas, copia previa o límite de lote.
5. **Caducar:** los datos temporales se borran y los persistentes tienen retención.

## Secretos

- Los tokens de APIs, la URL de alertas y las credenciales de base de datos viven en GitHub Secrets, en el gestor del servidor o en variables del entorno; nunca en el código, `workflow`, `Dockerfile` ni `compose.yaml`.
- Si un secreto se ha commiteado, se considera comprometido: se rota y se revisan los accesos.
- Las alertas no incluyen secretos ni cuerpos de datos; incluyen clave, código y un identificador de ejecución.
- La configuración se valida al arrancar; si falta un secreto obligatorio, la tarea falla con `2` sin volcar el valor.

## Datos y ficheros

- Solo se procesan los campos necesarios; los ficheros completos no se cargan en memoria si se pueden procesar por líneas.
- Las rutas se resuelven con `.resolve()` y se comprueban contra el directorio permitido; una ruta que sale del árbol se rechaza.
- Las escrituras son atómicas: fichero temporal en el mismo directorio y `os.replace`.
- Los ficheros con datos personales se crean con permisos `0600`; los directorios, `0700`. En Windows, ACL del perfil y fuera de carpetas compartidas.
- Los temporales se crean con `tempfile` y se limpian en `finally`.
- No se sigue un enlace simbólico al escribir salvo que la tarea lo declare y lo justifique.

## Acciones destructivas

- Borrar, sobrescribir o mover datos exige una guarda: `TAREA_PERMITIR_BORRADO=true`, límite de lote y copia previa.
- La tarea calcula primero cuántos elementos afectaría y los registra; si supera el límite, aborta con `1`.
- Sin modo `--dry-run` no se prueba una acción destructiva en producción; el modo simula y registra lo que haría.
- Las operaciones por lote tienen un tamaño máximo y un punto de reanudación; un fallo no deja el lote a medias sin registro.
- Nunca se borra un directorio completo desde una ruta calculada con datos externos.

## APIs y entrada externa

- Los datos de APIs se validan contra un esquema antes de usarlos.
- Las consultas HTTP usan timeout, TLS y un cliente con reintentos acotados; no se aceptan redirecciones a dominios arbitrarios.
- Los identificadores se validan por formato y longitud; no se usan como rutas ni como SQL.
- Los ficheros de entrada se validan por tipo y tamaño; no se descomprimen sin límite.
- Las credenciales de terceros se limitan al permiso mínimo y a la cuenta necesaria.

## SQLite

- La base vive en una ruta con permisos `0600`; en Windows, ACL del perfil.
- Las consultas son parametrizadas; prohibido concatenar SQL con entrada externa.
- Las copias de seguridad se cifran o se guardan en un volumen restringido y siguen la retención.
- El bloqueo y el registro de ejecución son transaccionales; un fallo no deja la clave como `hecho`.

## Registro y alertas

- Se registra la clave, la fase, el resultado y la duración; nunca el contenido de las filas ni datos personales.
- La alerta de fallo incluye el código, la clave y el identificador de ejecución; no incluye trazas con datos.
- El canal de alertas es un secreto; la URL no se registra.
- Los logs tienen retención (por ejemplo, 30 días) y no se usan como almacén de negocio.

## Ejemplo ligero: borrar ficheros antiguos

Incorrecto:

```python
def limpiar(directorio: Path) -> None:
    for fichero in directorio.glob("**/*"):
        if fichero.stat().st_mtime < time.time() - 30 * 86400:
            fichero.unlink()
```

Correcto:

```python
def limpiar(directorio: Path, ahora: datetime, permitir_borrado: bool) -> int:
    """Borra ficheros antiguos dentro del directorio permitido, con guardas."""
    if not permitir_borrado:
        raise ErrorDeDominio("borrado.no_permitido", "El borrado no está habilitado.")
    candidatos = seleccionar_antiguos(directorio, ahora, limite=100)
    if len(candidatos) > 100:
        raise ErrorDeDominio("borrado.lote_grande", "El lote supera el límite.")
    for fichero in candidatos:
        fichero.unlink(missing_ok=True)
    return len(candidatos)
```

| Mal | Bien |
|---|---|
| Borrar con una ruta calculada desde la API | Resolver y comprobar el directorio permitido |
| Sin límite de lote | Límite y aborto si se supera |
| Sin copia ni dry-run | Simulación y copia previa |
| Registrar el contenido borrado | Registrar el recuento y la clave |
| URL de alertas en el código | Secreto del entorno |

## Incidentes

1. Contener: revocar tokens, detener el workflow y deshabilitar el schedule.
2. Evaluar: qué datos, cuántas ejecuciones y durante cuánto tiempo.
3. Restaurar desde la copia si se borró algo.
4. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.
5. Añadir una prueba de regresión si el fallo era de código.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] Los secretos están fuera del repositorio y de los logs; la configuración falla con `2` si faltan.
- [ ] Las rutas se resuelven y se limitan al directorio permitido.
- [ ] Las acciones destructivas tienen guarda, límite de lote y copia o dry-run.
- [ ] Las APIs externas usan timeout, TLS y validación de entrada.
- [ ] SQLite usa permisos restringidos y consultas parametrizadas.
- [ ] Las alertas no incluyen secretos ni datos personales.
- [ ] La retención de logs y datos está definida.

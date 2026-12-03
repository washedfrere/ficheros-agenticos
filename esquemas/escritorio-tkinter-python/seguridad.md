# Seguridad

Qué decide: cómo se tratan los ficheros, los secretos y los datos personales. Una aplicación de escritorio se ejecuta con los permisos de la persona que la usa; un fallo aquí puede sobrescribir documentos o filtrar credenciales en un registro. Cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Ayuda, versión, recursos gráficos | Sin restricción |
| Interno | Rutas locales, configuración no sensible | No se publica; acceso del usuario |
| Personal | Correo, teléfono, nombre, IP, historial | Minimizar, no registrar y definir retención |
| Sensible | Credenciales, tokens, claves, datos de salud o pago | Nunca en registros, argumentos ni ficheros legibles por terceros |

Ante la duda, se trata como sensible.

## Principios

1. **Minimizar:** solo se lee y se guarda lo necesario para la función.
2. **No exponer:** nada sensible en registros, títulos de ventana, mensajes de error ni nombres de fichero.
3. **No confiar en la entrada:** rutas, nombres y contenidos se validan antes de usarlos.
4. **No destruir:** no se sobrescribe sin confirmación; las escrituras son atómicas.
5. **Caducar:** los datos temporales se borran al cerrar; los persistentes tienen retención.

## Rutas y ficheros

- Toda ruta se maneja con `pathlib.Path` y se resuelve con `.resolve()` antes de comparar o escribir.
- Si la aplicación acepta un nombre relativo, se comprueba que el destino sigue dentro del directorio permitido; si no, se rechaza con `ErrorDeDominio`.
- Prohibido `shell=True` en `subprocess`; los argumentos se pasan como lista.
- Las escrituras se hacen en un fichero temporal del mismo directorio y se renombran al final (`os.replace`), para no dejar el destino a medias.
- No se siguen enlaces simbólicos al escribir salvo que la acción lo declare y lo confirme la persona.
- Los ficheros con datos personales o credenciales se crean con permisos `0600`; los directorios, `0700`.
- En Windows no hay permisos POSIX: se usan las ACL del perfil y se evita escribir en rutas compartidas o sincronizadas.
- Los temporales se crean con `tempfile` y se limpian en un `finally`.
- No se borran directorios completos sin una confirmación explícita; una casilla de «no volver a preguntar» no equivale a `rm -rf`.

## Secretos y configuración

- Los secretos se leen de variables de entorno o del gestor de secretos del sistema; nunca de la línea de comandos ni de un campo de texto que se registre.
- El fichero de configuración vive en `$XDG_CONFIG_HOME/<producto>/config.toml` (o `~/.config/...`; en Windows, `%APPDATA%\<producto>\config.toml`) con permisos `0600`.
- `.env.example` se versiona con nombres y valores inocuos; `.env` está ignorado.
- No se imprimen secretos en mensajes de error, registros ni títulos de ventana.
- Si un secreto se ha commiteado, se considera comprometido: se rota y se revisan los accesos.

## Datos personales

- Solo se leen los campos necesarios; los ficheros completos no se cargan en memoria si se pueden procesar por líneas.
- No se registran correos, teléfonos, nombres ni contenidos de formularios; se registra el recuento y el identificador de la operación.
- Los datos temporales se borran al cerrar; los persistentes tienen plazo y la aplicación ofrece una acción de borrado.
- Los mensajes de error no incluyen la línea completa si puede contener datos personales.
- Los datos se muestran en la ventana, no se copian al portapapeles sin una acción explícita.

## Registro y errores

- El registro va a un fichero del usuario; nunca a un recurso compartido.
- No se registran secretos ni datos personales.
- Los errores muestran un mensaje claro en un `messagebox`; la traza se queda en el registro local.
- Una traza solo se muestra si la persona activa el modo de diagnóstico.
- Los diálogos no revelan rutas internas más allá de lo necesario.

## Ejemplo ligero: exportar un informe

La acción recibe un destino y un contenido. No debe escribir fuera del directorio permitido ni sobrescribir sin confirmación.

Incorrecto:

```python
def exportar(destino: str, contenido: str) -> None:
    Path(destino).write_text(contenido)
```

Correcto:

```python
def exportar(destino: Path, contenido: str, forzar: bool) -> None:
    """Exporta un informe de forma atómica y sin salir del directorio permitido."""
    ruta = destino.resolve()
    if ruta.exists() and not forzar:
        raise ErrorDeDominio("salida.existe", "El fichero de salida ya existe.")
    escribir_atomico(ruta, contenido)
```

| Mal | Bien |
|---|---|
| Escribir en la ruta que llega sin resolver | Resolver y comprobar el destino |
| `write_text` directo | Temporal y `os.replace` |
| Registrar el contenido | Registrar el recuento |
| `chmod 0644` para un fichero con datos | `0600` |
| Copiar datos al portapapeles sin avisar | Acción explícita y confirmación |

## Incidentes

1. Contener: revocar el token o retirar la versión afectada.
2. Rotar: emitir credenciales nuevas y comprobar que las antiguas no funcionan.
3. Evaluar: qué ficheros, qué datos y durante cuánto tiempo.
4. Notificar según la normativa aplicable.
5. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] Las rutas se resuelven y se comprueban antes de leer o escribir.
- [ ] No hay `shell=True` ni secretos en campos visibles o registros.
- [ ] Las escrituras son atómicas y respetan la confirmación.
- [ ] Los ficheros sensibles se crean con permisos `0600`.
- [ ] Los registros no contienen secretos ni datos personales.
- [ ] Los temporales se limpian y la retención está definida.
- [ ] Los errores no revelan rutas o datos internos más allá de lo necesario.

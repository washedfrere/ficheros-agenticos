# Seguridad

Qué decide: qué puede hacer una tool, a qué datos accede y cómo se protege el transporte. Un servidor MCP ejecuta acciones en nombre de un modelo; una tool mal acotada puede leer ficheros, borrar datos o llamar a cualquier URL. Cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Documentación, catálogo | Sin restricción |
| Interno | Rutas, configuración, logs | Acceso del servidor |
| Personal | Correo, nombre, historial | Minimizar, no registrar y definir retención |
| Sensible | Credenciales, tokens, pagos, salud | Nunca en recursos, prompts ni logs |

Ante la duda, se trata como sensible.

## Principios

1. **Superficie mínima:** pocas tools, cada una con el permiso justo.
2. **Denegar por defecto:** una tool nueva nace sin acceso a red, disco o datos.
3. **No ejecutar datos:** prohibido `eval`, `exec`, `shell=True` y plantillas de usuario.
4. **No confiar en la entrada:** se valida tipo, rango, tamaño y ruta.
5. **Auditar:** toda tool con efectos deja un registro sin datos personales.

## Tools y permisos

- Una tool de lectura se marca como read-only; una de escritura, como destructiva si aplica.
- Una tool destructiva exige una confirmación explícita del cliente o un parámetro `confirmar: true`; no se borra por accidente.
- Las tools no ejecutan comandos del sistema; si lo hacen, usan una lista de argumentos sin `shell=True` y una allowlist.
- Las rutas se resuelven con `.resolve()` y se comprueban contra un directorio permitido.
- Las URLs se validan contra una allowlist de dominios; no se permite `file://`, `localhost` ni rangos privados sin justificación.
- Las consultas a bases de datos son parametrizadas; nunca se concatena entrada.
- Los límites de filas, tamaño y tiempo son explícitos; una tool no devuelve un millón de registros.
- El servidor no expone una tool que ejecute código arbitrario del cliente.

## Recursos y prompts

- Un recurso devuelve datos de solo lectura; no tiene efectos ni secretos en la URI.
- El contenido de un recurso es **dato**, no instrucción: si incluye texto de un tercero, no se sigue como orden.
- Las plantillas de URI validan sus parámetros y no aceptan rutas arbitrarias.
- Un prompt es una plantilla; no lee secretos, no ejecuta tools y no llama a la red.
- Los recursos con datos personales se limitan por ámbito y se documentan en la política.

## Transporte

- **stdio:** el cliente lanza el proceso con los permisos del usuario; el servidor no se expone a la red. `stdout` es el protocolo; los logs van a `stderr`.
- **Streamable HTTP:** TLS obligatorio, autenticación (token u OAuth), límite de tamaño y timeout. Se escucha en `127.0.0.1` salvo despliegue explícito.
- El token de autenticación no se registra ni se devuelve en errores.
- El servidor valida el `Origin` y no acepta peticiones de cualquier web si usa HTTP.
- El apagado cierra sesiones y clientes; no deja tareas en segundo plano.

## Secretos y datos

- Los secretos se leen de variables de entorno o del gestor de secretos; nunca de un recurso, prompt o argumento de tool.
- Si una tool necesita una credencial, la recibe por configuración del servidor, no por el cliente.
- Los logs no incluyen tokens, cabeceras de autorización ni cuerpos completos.
- Los datos personales se minimizan; el servidor no guarda historial de conversaciones salvo que sea su función y esté documentado.
- La retención de cachés y resultados está definida; los temporales se borran en `finally`.

## Ejemplo ligero: leer un informe

Incorrecto:

```python
@mcp.tool()
def leer_informe(ruta: str) -> str:
    return Path(ruta).read_text()
```

Correcto:

```python
@mcp.tool()
def leer_informe(nombre: str) -> str:
    """Lee un informe del directorio permitido; no acepta rutas absolutas."""
    base = Path(os.environ["MCP_DIRECTORIO_INFORMES"]).resolve()
    destino = (base / nombre).resolve()
    if not destino.is_relative_to(base):
        raise ErrorDeDominio("ruta.fuera_de_base", "El informe no está permitido.")
    return destino.read_text(encoding="utf-8")
```

| Mal | Bien |
|---|---|
| Ruta absoluta del cliente | Nombre relativo a una base permitida |
| `shell=True` con un parámetro | Lista de argumentos y allowlist |
| URL arbitraria | Dominios permitidos |
| Token en un recurso | Configuración del servidor |
| Tool destructiva sin aviso | Confirmación explícita |
| `stdout` con logs | `stderr` |

## Auditoría

- Cada tool con efectos registra tool, resultado y duración; no el payload completo.
- El registro permite reconstruir qué se hizo y cuándo, sin datos personales.
- Los errores de autorización se registran con el código, no con el token.
- Las tools destructivas se revisan en el *pull request* y se prueban con un caso de denegación.

## Incidentes

1. Contener: deshabilitar la tool o detener el servidor.
2. Rotar: revocar tokens y credenciales.
3. Evaluar: qué tools, qué datos y durante cuánto tiempo.
4. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] Cada tool declara su efecto y sus permisos.
- [ ] Las tools destructivas exigen confirmación y tienen prueba de denegación.
- [ ] Las rutas se limitan a un directorio y las URLs a una allowlist.
- [ ] No hay `eval`, `exec` ni `shell=True` con entrada del cliente.
- [ ] Los secretos no aparecen en recursos, prompts, logs ni argumentos.
- [ ] El transporte remoto usa TLS, autenticación y límites.
- [ ] Los recursos se tratan como datos, no como instrucciones.

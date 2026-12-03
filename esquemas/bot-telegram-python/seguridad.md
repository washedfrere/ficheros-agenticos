# Seguridad

Qué decide: cómo se protege el token, quién puede usar el bot, qué datos se guardan y qué no puede salir del proceso. Un bot recibe eventos de terceros y ejecuta acciones en nombre del propietario; cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Comandos, ayuda, textos | Sin restricción |
| Interno | `chat_id`, `user_id`, estado de conversación | No se publica; acceso del bot |
| Personal | Nombre, usuario de Telegram, mensajes, correo | Minimizar, no registrar y definir retención |
| Sensible | Token del bot, `secret_token`, claves de API, pagos | Nunca en el repositorio, logs ni mensajes |

Ante la duda, se trata como sensible.

## Principios

1. **Minimizar:** solo se guarda lo necesario para el comando; el historial de mensajes no se almacena por defecto.
2. **No exponer:** el token y los secretos no aparecen en logs, errores, mensajes ni capturas.
3. **No confiar en el remitente:** el `user_id` y el `chat_id` se validan; el `username` no es identidad.
4. **Denegar por defecto:** los comandos de administración exigen lista blanca.
5. **Caducar:** los datos personales tienen plazo y el usuario puede pedir borrado.

## Token y secretos

- El token se obtiene de BotFather y vive en `BOT_TOKEN` o en el gestor de secretos; nunca en el código, `Dockerfile`, `compose.yaml` ni el historial.
- Si el token se filtra, se revoca en BotFather y se emite uno nuevo; borrarlo del último commit no basta.
- El `secret_token` del webhook es distinto del token del bot y se valida en cada petición.
- Las claves de APIs externas siguen la misma regla: entorno o gestor de secretos, nunca en el repositorio.
- La configuración se valida al arrancar; si falta el token, el proceso no inicia.

## Administración y permisos

- Los comandos de administración comprueban `BOT_ADMIN_IDS` contra `update.effective_user.id`; no contra el nombre de usuario.
- La lista de administradores se configura por entorno y no se puede modificar desde el chat.
- Un usuario normal no puede ejecutar comandos de administración ni ver datos de otros.
- Los botones en línea validan la acción y el propietario del flujo antes de ejecutar; un `callback_data` no concede permisos.
- Los flujos de conversación comprueban que el `chat_id` del estado coincide con el del update.

## Webhook

- HTTPS obligatorio; el bot solo escucha en `localhost` detrás de un proxy que termina TLS.
- La ruta del webhook es secreta y el `secret_token` se valida con `X-Telegram-Bot-Api-Secret-Token`.
- Se registran solo los tipos de update que el bot usa (`allowed_updates`).
- No se confía en la IP de origen: Telegram cambia de rangos; la autenticación es el `secret_token`.
- En desarrollo se usa long polling; no se expone un webhook sin TLS.

## Datos y mensajes

- No se guarda el texto de los mensajes salvo que el comando lo necesite; si se guarda, se documenta el motivo y la retención.
- El `chat_id` y el `user_id` son datos internos; se guardan para responder y se borran cuando el usuario pide baja.
- El `username` puede cambiar y no es identidad; se guarda solo como dato de contacto opcional.
- Los ficheros se descargan con un límite de tamaño y se validan por tipo; no se ejecutan ni se sirven sin comprobar.
- El texto del usuario se escapa antes de interpolarlo en HTML o MarkdownV2.
- Los datos de pago o salud no se piden por chat; si el flujo los necesita, se deriva a un canal seguro.

## SQLite y ficheros

- La base de datos vive en una ruta con permisos `0600`; en Windows, ACL del perfil y fuera de carpetas compartidas.
- Las consultas son parametrizadas; prohibido concatenar SQL con texto del usuario.
- Las copias de seguridad se cifran o se guardan en un volumen restringido y siguen la misma retención.
- Los temporales se crean con `tempfile`, se borran en `finally` y no se comparten entre usuarios.

## Abuso y límites

- Se aplica un límite por chat y por usuario para comandos costosos; al superarlo, se responde con un aviso y se ignora el resto.
- Se respeta `RetryAfter` de Telegram; no se reintenta en bucle.
- Se ignoran updates duplicados por `update_id`.
- Los mensajes largos se truncan o se dividen; no se reenvían sin control.
- Un usuario que abusa se puede bloquear por `user_id`; el bloqueo se registra sin datos personales innecesarios.

## Ejemplo ligero: /start

Incorrecto:

```python
async def manejar_start(update, contexto):
    print("TOKEN", contexto.bot.token)
    print("mensaje", update.message.text)
    await update.message.reply_text(f"Hola {update.effective_user.username}")
```

Correcto:

```python
async def manejar_start(update: Update, contexto: ContextTypes.DEFAULT_TYPE) -> None:
    """Registra al usuario y muestra la bienvenida."""
    usuario = update.effective_user
    if usuario is None or update.effective_message is None:
        return
    await registrar_usuario(usuario.id)
    await update.effective_message.reply_text(BIENVENIDA)
```

| Mal | Bien |
|---|---|
| Registrar el token | Nunca registrar secretos |
| Registrar el texto del mensaje | Registrar el tipo de evento y el resultado |
| Confiar en `username` para permisos | Comprobar `user_id` |
| Guardar todo el historial | Guardar solo lo necesario |
| Webhook sin `secret_token` | Validar la cabecera secreta |
| `parse_mode` con texto sin escapar | Escapar el texto del usuario |

## Incidentes

1. Contener: revocar el token en BotFather y detener el proceso.
2. Rotar: emitir un token nuevo y actualizar el secreto del despliegue.
3. Evaluar: qué datos, cuántos usuarios y durante cuánto tiempo.
4. Notificar según la normativa aplicable.
5. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] El token y el `secret_token` están fuera del repositorio y de los logs.
- [ ] Los comandos de administración comprueban `user_id`, no `username`.
- [ ] El webhook usa HTTPS y valida `X-Telegram-Bot-Api-Secret-Token`.
- [ ] No se guarda el texto de los mensajes sin motivo y retención.
- [ ] Los ficheros tienen límite de tamaño y validación de tipo.
- [ ] Las consultas SQLite son parametrizadas y la base tiene permisos restringidos.
- [ ] Hay límites por chat y se respeta `RetryAfter`.

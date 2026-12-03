# Seguridad

Qué decide: cómo se tratan los datos personales y sensibles, qué permisos tiene cada función y qué no puede salir de AWS. Se aplica siempre que la función reciba datos de personas, credenciales o eventos de terceros; cuando existe conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Catálogo, configuración no sensible | Sin restricción |
| Interno | Métricas agregadas, identificadores internos | No se publica; acceso del equipo |
| Personal | Correo, teléfono, nombre, IP, historial de uso | Minimizar, cifrar en tránsito y definir retención |
| Sensible | Salud, credenciales, pago, menores, ubicación precisa | No se recoge sin base legal y revisión; nunca en registros |

Ante la duda, se trata como sensible.

## Principios

1. **Minimizar:** solo el dato imprescindible para la función. Si no se usa, no se guarda.
2. **Finalidad:** cada dato tiene un uso declarado; reutilizarlo exige revisión.
3. **No exponer:** nada sensible en registros, mensajes de error, nombres de recursos ni respuestas.
4. **Caducar:** todo dato personal tiene plazo de borrado y el borrado se prueba.
5. **Revocar:** un secreto expuesto se rota; no se parchea ni se confía en haberlo borrado del último commit.

## IAM y permisos

- Un rol por función, con permisos sobre recursos concretos. Prohibido `"Resource": "*"` y `"Action": "*"`.
- Los permisos se declaran en CDK junto al recurso; no se añaden a mano en la consola.
- `iam:PassRole` se limita a los roles que la función necesita, nunca a todos.
- Las funciones no comparten rol salvo que compartan exactamente los mismos permisos.
- El acceso a S3, DynamoDB, SQS o Secrets Manager se limita por ARN y, cuando aplique, por condición.
- Los permisos se revisan al cambiar el flujo: un permiso que ya no se usa se retira.

## Secretos y configuración

- Los secretos viven en Secrets Manager o SSM Parameter Store; nunca en el código, en `cdk.json`, en el contexto de CDK ni en variables de entorno en claro.
- Las variables de entorno de Lambda se cifran con una clave KMS gestionada por el proyecto.
- `.env.example` se versiona con nombres y valores inocuos; `.env` está ignorado.
- Los valores se leen una vez al arrancar y se cachean; no se consulta Secrets Manager en cada invocación.
- Si un secreto se ha commiteado, se considera comprometido: se rota, se revisan accesos y se documenta el incidente.

## Eventos y datos de entrada

- El evento se valida contra un esquema antes de usarlo: campos obligatorios, tipos, tamaños y límites.
- No se confía en cabeceras, `requestContext` ni identidad enviada por el cliente sin verificar el autorizador.
- Los datos personales del evento no se registran completos; se registra el identificador y el resultado.
- Los eventos grandes se procesan sin volcar el cuerpo a los logs; si hace falta depurar, se muestrea y se redacta.
- Los identificadores que llegan del exterior se usan como claves solo tras validar formato y longitud.

## Almacenamiento y retención

| Dato | Dónde | Retención |
|---|---|---|
| Registros de CloudWatch | Grupo de logs de la función | 30 días |
| Eventos fallidos | Cola de errores o S3 | 14 días |
| Datos de negocio | DynamoDB / S3 | La del contrato; TTL o ciclo de vida |
| Secretos | Secrets Manager | Rotación definida |

- S3 y DynamoDB se cifran en reposo; el tráfico usa TLS.
- Los buckets y tablas tienen políticas de ciclo de vida o TTL cuando el dato caduca.
- No se guardan copias locales ni en `/tmp` más allá de la invocación.

## Registro y errores

- Se registra `request_id`, función, evento y resultado; nunca el payload completo.
- Los mensajes de error al cliente son genéricos; el detalle con traza se queda en CloudWatch.
- No se registran tokens, cabeceras de autorización ni cuerpos de formularios.
- Los logs no se usan como almacén de negocio.

## Ejemplo ligero: webhook con correo

Una función recibe un alta de boletín desde API Gateway. Solo necesita el correo y el consentimiento. Guarda el correo con fecha y origen, no guarda la IP, no registra el cuerpo y borra a los 30 días de la baja.

Incorrecto:

```python
def handler(evento, contexto):
    print("evento", evento)
    correo = evento["body"]["correo"]
    tabla.put_item(Item={"correo": correo, "ip": evento["requestContext"]["identity"]["sourceIp"]})
    return {"ok": True}
```

Correcto:

```python
def handler(evento: dict[str, object], contexto: object) -> dict[str, object]:
    """Registra un alta de boletín."""
    entrada = AltaBoletin.validar(evento)
    suscripcion = registrar_suscripcion(entrada.correo)
    registro.info("suscripcion.creada", suscripcion_id=suscripcion.id)
    return {"suscripcion_id": suscripcion.id}
```

| Mal | Bien |
|---|---|
| Registrar el evento completo | Registrar el identificador y el evento |
| Guardar la IP «por si acaso» | No guardarla |
| Devolver la traza al cliente | Mensaje genérico y traza en CloudWatch |
| Permiso `s3:*` sobre `*` | Permiso concreto sobre el bucket y la clave |
| Correo en el nombre del recurso | Identificador opaco |

## Incidentes

1. Contener: deshabilitar la función o revocar el rol.
2. Rotar: emitir credenciales nuevas y comprobar que las antiguas no funcionan.
3. Evaluar: qué datos, cuántas personas y durante cuánto tiempo.
4. Notificar según la normativa aplicable.
5. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md` con causa, alcance y medida correctora.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal. Si la función trata datos de salud, menores o pagos, se añade revisión específica antes de desplegar.

## Verificación

- [ ] Existe un inventario de datos: qué se recibe, dónde se guarda, para qué y cuánto tiempo.
- [ ] Cada función tiene su rol y permisos sobre recursos concretos.
- [ ] Ningún secreto está en código, `cdk.json`, contexto de CDK o variable de entorno en claro.
- [ ] El evento se valida y no se registra completo.
- [ ] La retención está definida y el borrado se ha probado.
- [ ] Los errores al cliente no revelan detalles internos.

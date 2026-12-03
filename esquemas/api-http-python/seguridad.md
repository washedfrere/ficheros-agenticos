# Seguridad

Qué decide: cómo se autentica, cómo se autoriza, qué datos se exponen y qué no puede salir del servicio. Una API pública amplía la superficie de ataque; cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Salud, versión, catálogo | Sin restricción |
| Interno | Métricas, identificadores internos | No se publica; acceso del equipo |
| Personal | Correo, teléfono, nombre, IP, historial | Minimizar, cifrar en tránsito y definir retención |
| Sensible | Credenciales, tokens, pago, salud, menores | Nunca en registros ni en respuestas de error |

Ante la duda, se trata como sensible.

## Principios

1. **Minimizar:** solo se recogen y devuelven los campos necesarios.
2. **No exponer:** nada sensible en logs, errores, URLs ni metadatos.
3. **No confiar en la entrada:** todo cuerpo, ruta y cabecera se valida.
4. **Denegar por defecto:** una ruta nueva nace protegida; se abre con una decisión explícita.
5. **Caducar:** tokens, sesiones y datos personales tienen plazo.

## Autenticación

- El servicio valida un token Bearer (JWT) emitido por un proveedor de confianza; no inventa su propio esquema sin revisión.
- El token se valida con firma, emisor, audiencia y expiración; se rechaza `alg: none` y las claves no permitidas.
- Las contraseñas, si existen, se guardan con Argon2id o bcrypt; nunca en claro ni con SHA-256 simple.
- El refresh token se guarda hasheado, rota en cada uso y se revoca al cerrar sesión.
- Los tokens no se registran ni se devuelven en la respuesta; el cliente los envía en `Authorization: Bearer`.
- Un token caducado devuelve `401`; uno válido sin permiso, `403`.

## Autorización

- Cada ruta declara el permiso o el rol que exige; no se asume que la UI lo oculta.
- La autorización se comprueba en el servidor para cada recurso, también en listados y exportaciones.
- El acceso a datos de otro usuario u organización se filtra en la consulta, no después de leerla.
- Los identificadores internos no conceden acceso por sí mismos; se comprueba la pertenencia.
- Los permisos se revisan al cambiar el flujo: uno que ya no se usa se retira.

## Entrada y salida

- Los contratos Pydantic usan `extra="forbid"` y límites de longitud, formato y rango.
- No se aceptan campos calculados por el cliente (`id`, `total`, `rol`) en una creación o actualización.
- SQLAlchemy parametriza las consultas; prohibido concatenar SQL con entrada del usuario.
- Los filtros y la ordenación se limitan a una lista blanca; no se acepta SQL, `sort` libre ni `where` arbitrario.
- Los errores de validación devuelven `422` con el campo y el motivo, sin volcar el cuerpo completo.
- Los cuerpos de error no incluyen trazas, nombres de tabla, consultas ni rutas del servidor.

## Red y configuración

- TLS obligatorio en producción; HSTS si el despliegue lo permite.
- CORS con orígenes explícitos; `allow_credentials=True` nunca con `*`.
- Cabeceras de seguridad: `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `X-Frame-Options` o CSP si hay UI.
- Límite de tasa en el gateway o en un middleware; `429` con `Retry-After`.
- Tamaño máximo de cuerpo y de subida; se rechaza lo que supere el límite antes de procesarlo.
- La base de datos usa un usuario con permisos mínimos; migraciones con un usuario distinto del de runtime.
- Secretos en Secrets Manager o variables del entorno del despliegue; nunca en el repositorio, `Dockerfile` ni `compose.yaml`.

## Datos personales

- Solo se guardan los campos necesarios; el resto se calcula o se descarta.
- Los cuerpos de petición no se registran; se registra el identificador, la ruta y el estado.
- Los datos personales tienen plazo de borrado y un proceso probado para ejercerlo.
- Las copias de seguridad siguen la misma retención y acceso restringido.
- Los listados paginan y limitan los campos; no se expone el histórico completo por defecto.

## Ejemplo ligero: listar pedidos de una organización

Incorrecto:

```python
@router.get("/pedidos")
def listar(sesion: Session = Depends(sesion_actual)) -> list[PedidoTabla]:
    return sesion.execute(select(PedidoTabla)).scalars().all()
```

Correcto:

```python
@router.get("/pedidos", response_model=list[PedidoRespuesta])
def listar_pedidos(
    repositorio: Annotated[RepositorioPedidos, Depends(repositorio_pedidos)],
    usuario: Annotated[Usuario, Depends(usuario_actual)],
) -> list[PedidoRespuesta]:
    """Lista los pedidos de la organización del usuario autenticado."""
    pedidos = repositorio.listar_por_organizacion(usuario.organizacion_id)
    return [PedidoRespuesta.desde_dominio(pedido) for pedido in pedidos]
```

| Mal | Bien |
|---|---|
| Filtrar por organización en Python después de leer todo | Filtrar en la consulta |
| Devolver la tabla completa | Devolver un contrato con los campos públicos |
| Registrar el cuerpo de la petición | Registrar el identificador y el estado |
| `allow_origins=["*"]` con credenciales | Orígenes explícitos |
| Usuario de base de datos con `SUPERUSER` | Permisos mínimos por tabla |

## Incidentes

1. Contener: revocar tokens, rotar credenciales y deshabilitar la ruta afectada.
2. Evaluar: qué datos, cuántas personas y durante cuánto tiempo.
3. Notificar según la normativa aplicable.
4. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md` con causa, alcance y medida correctora.
5. Añadir una prueba de regresión si el fallo era de código.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] Cada ruta declara autenticación y permiso; las nuevas nacen protegidas.
- [ ] El token se valida con firma, emisor, audiencia y expiración.
- [ ] Los contratos rechazan campos desconocidos y calculados.
- [ ] Las consultas filtran por usuario u organización y están parametrizadas.
- [ ] CORS, TLS, límites y cabeceras están configurados.
- [ ] Los logs no contienen cuerpos, tokens ni datos personales.
- [ ] La retención y el borrado están definidos y probados.

# Seguridad

Qué decide: qué permisos concede la infraestructura, qué datos expone y cómo se despliega sin abrir la cuenta. Un error en CDK se convierte en un recurso real en AWS; cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Documentación, endpoints públicos previstos | Se revisa y se limita |
| Interno | Nombres de recursos, cuentas, regiones | No se publica en el repositorio |
| Personal | Datos de usuarios en S3, DynamoDB o logs | Minimizar, cifrar y definir retención |
| Sensible | Credenciales, claves KMS, secretos, pagos | Nunca en código, TOML ni contexto |

Ante la duda, se trata como sensible.

## Principios

1. **Mínimo privilegio:** cada rol solo puede lo que necesita, sobre recursos concretos.
2. **Denegar por defecto:** un bucket, una cola o una API nacen privados.
3. **Cifrar:** datos en reposo y en tránsito; claves gestionadas y rotación.
4. **No exponer:** nada sensible en `cdk.context.json`, plantillas, logs ni salidas.
5. **Revisar antes de aplicar:** `cdk diff` y aprobación para cambios destructivos.

## IAM

- Prohibido `"Action": "*"` y `"Resource": "*"`; si es imprescindible, se acota por condición y se documenta.
- Un rol por función o servicio; no se comparte un rol entre cargas con permisos distintos.
- Las políticas de confianza limitan la entidad que puede asumir el rol; nunca `Principal: "*"` sin condición.
- `iam:PassRole` se limita a los roles necesarios.
- Los permisos se declaran en el constructo que crea el recurso; no se añaden a mano en la consola.
- Se revisan los permisos al cambiar el flujo; uno que ya no se usa se retira.
- Los roles de despliegue de CI tienen mínimo privilegio y no usan credenciales de larga duración.

## Secretos y configuración

- Los secretos viven en Secrets Manager o SSM Parameter Store; nunca en `entornos/*.toml`, `cdk.json`, el código ni `cdk.context.json`.
- Las variables de entorno de una Lambda no llevan secretos en claro; se referencian por ARN.
- `cdk.context.json` se versiona solo si es estable y no contiene cuentas, rutas o datos sensibles.
- La cuenta y la región se leen de configuración; no se hardcodean.
- Si un secreto se ha commiteado, se considera comprometido: se rota y se revisan accesos.

## Red y exposición

- Los buckets S3 bloquean el acceso público salvo que el caso de uso lo exija y se documente.
- Las bases de datos y colas viven en subredes privadas; solo los recursos que las necesitan las alcanzan.
- Los security groups abren solo puertos y orígenes necesarios; nada de `0.0.0.0/0` en administración.
- Los endpoints públicos usan TLS, autenticación y límites; se documenta quién puede llamarlos.
- CloudFront, API Gateway y balanceadores tienen WAF o límites si están expuestos a Internet.
- Los logs de acceso y de flujo se activan donde aportan; no se registran datos personales completos.

## Datos

- S3, DynamoDB, EBS, RDS y colas se cifran en reposo; tráfico con TLS.
- Los buckets de datos tienen versionado, ciclo de vida y retención explícita.
- `RemovalPolicy.RETAIN` en datos de producción; `DESTROY` solo en dev y con motivo.
- Las copias de seguridad y la restauración se prueban; no basta con activarlas.
- Los datos personales se minimizan y tienen plazo; el borrado se propaga a las copias.
- Los logs de CloudWatch tienen retención; no se guardan indefinidamente por defecto.

## Despliegue

- `cdk bootstrap` se ejecuta una vez por cuenta/región y se documenta; el estado no se versiona.
- `npx cdk diff` se revisa antes de aplicar; un reemplazo de recurso con datos exige aprobación.
- Los cambios destructivos (`DESTROY`, reemplazo de bucket o tabla) se marcan en el PR.
- El despliegue se hace desde CI con un rol de mínimo privilegio y aprobación para prod.
- CloudTrail está activo; los cambios de IAM y de datos se auditan.
- Las alarmas de coste y de errores existen; un recurso huérfano se detecta.

## Cadena de suministro

- `uv.lock` se versiona; la CI instala con `uv sync --frozen`.
- `pip-audit` sin vulnerabilidades altas ni críticas antes de desplegar.
- Las dependencias de CDK se fijan y se actualizan con `cdk diff` y pruebas.
- Las GitHub Actions se fijan a versiones estables; los tokens de AWS son de corta duración.

## Ejemplo ligero: bucket de datos

Incorrecto:

```python
bucket = s3.Bucket(self, "Datos", public_read_access=True)
rol = iam.Role(self, "Rol", assumed_by=iam.AnyPrincipal())
rol.add_to_policy(iam.PolicyStatement(actions=["s3:*"], resources=["*"]))
```

Correcto:

```python
bucket = s3.Bucket(
    self,
    "Datos",
    encryption=s3.BucketEncryption.S3_MANAGED,
    block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
    removal_policy=RemovalPolicy.RETAIN,
    versioned=True,
)
rol = iam.Role(self, "RolLectura", assumed_by=iam.ServicePrincipal("lambda.amazonaws.com"))
bucket.grant_read(rol)
```

| Mal | Bien |
|---|---|
| Bucket público | Bloqueo de acceso público |
| `Action: "*"`, `Resource: "*"` | Permiso concreto sobre el recurso |
| Secreto en TOML | Secrets Manager o SSM |
| `RETAIN` en dev sin motivo | Política explícita por entorno |
| `cdk deploy` sin diff | `cdk diff` y aprobación |
| `cdk.context.json` con cuentas | Contexto mínimo o ignorado |

## Incidentes

1. Contener: revocar credenciales, cerrar el acceso público y rotar claves.
2. Evaluar: qué recursos, qué datos y durante cuánto tiempo.
3. Restaurar desde copia si se borró algo.
4. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] Ningún rol usa `*` sin justificación y condición.
- [ ] Los buckets y colas son privados por defecto y están cifrados.
- [ ] Los secretos están fuera de TOML, código y contexto.
- [ ] Cuenta y región se leen de configuración.
- [ ] `cdk diff` se revisa y los cambios destructivos se aprueban.
- [ ] CloudTrail, retención de logs y copias están configurados y probados.
- [ ] `uv.lock` y `pip-audit` están al día.

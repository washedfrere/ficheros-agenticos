# Seguridad

Qué decide: cómo se tratan los datos personales y sensibles, dónde pueden vivir y qué no puede salir del sistema. Se copia solo si el proyecto recoge, almacena o transmite datos de personas; cuando existe, prevalece sobre cualquier regla técnica de este marco.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Catálogo, nombre comercial | Sin restricción |
| Interno | Métricas agregadas, identificadores internos | No se publica; acceso del equipo |
| Personal | Correo, teléfono, nombre, IP, historial de uso | Minimizar, cifrar en tránsito y definir retención |
| Sensible | Salud, credenciales, pago, menores, ubicación precisa | No se recoge sin base legal y revisión; nunca en el cliente ni en registros |

Ante la duda, se trata como sensible.

## Principios

1. **Minimizar:** solo el dato imprescindible para la función. Si no se usa, no se recoge.
2. **Finalidad:** cada dato tiene un uso declarado; reutilizarlo exige revisión.
3. **No exponer:** nada sensible en la URL, en los registros, en analítica, en mensajes de error ni en el bundle del cliente.
4. **Caducar:** todo dato personal tiene plazo de borrado y el borrado se prueba.
5. **Revocar:** un secreto expuesto se rota; no se parchea ni se confía en haberlo borrado del último commit.

## Por canal

| Canal | Regla |
|---|---|
| Formularios | Solo campos necesarios, etiqueta visible, finalidad y consentimiento cuando proceda |
| Transporte | HTTPS; `POST` con cuerpo JSON, nunca datos personales en la *query string* |
| Cliente | `localStorage` solo para preferencias no sensibles; la sesión va en cookie `httpOnly`, `Secure` y `SameSite=Lax` |
| Servidor | Validar la entrada y autorizar en cada petición; ocultar un botón no es seguridad |
| Registros | Identificadores y códigos, nunca el contenido del dato |
| Analítica | Sin datos personales; sin grabación de sesión sobre campos de formulario |
| Errores | Mensaje genérico para la persona; detalle técnico sin datos para el registro |

## Retención

Cada dato tiene una fila. Ajustar los plazos a la normativa aplicable y al contrato con la persona.

| Dato | Plazo | Acción al vencer |
|---|---|---|
| Correo de suscripción | Mientras dure la suscripción + 30 días | Borrado |
| IP en registros | 30 días | Anonimizar |
| Sesión | 24 horas | Expirar |
| Datos de pedido | Plazo fiscal aplicable | Archivar con acceso restringido |

## Ejemplo ligero: alta en un boletín

Se recoge **solo el correo**, con consentimiento explícito. Se envía por `POST` sobre HTTPS, se guarda en el servidor con fecha y origen, y se borra 30 días después de la baja. No se guarda la IP, no se envía el correo a analítica y el registro solo anota el identificador interno.

Incorrecto:

```ts
const correo = new URLSearchParams(location.search).get('correo') ?? ''
localStorage.setItem('correo', correo)
console.log('nuevo suscriptor', correo)
```

Correcto:

```ts
async function solicitarAlta(correo: string): Promise<void> {
  const respuesta = await fetch('/api/suscripciones', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ correo }),
  })

  if (!respuesta.ok) {
    throw new ErrorDeDominio('suscripcion.fallida', 'No se ha podido completar el alta.')
  }
}
```

En el servidor:

```ts
registro.info('suscripcion.creada', { id: suscripcion.id })
```

Nunca:

```ts
registro.info('suscripcion.creada', { correo })
```

| Mal | Bien |
|---|---|
| `GET /alta?correo=…` | `POST /api/suscripciones` con cuerpo JSON |
| Guardar el correo en `localStorage` | Nada en el cliente, o cookie `httpOnly` si hay sesión |
| Registrar el correo | Registrar el identificador |
| Guardar la IP «por si acaso» | No guardarla |
| Conservar hasta que alguien lo borre a mano | Borrado automático a los 30 días de la baja |
| Enviar el correo a analítica | Solo el evento agregado, sin identificadores |

## Secretos y accesos

- Los secretos siguen `dependencias.md`: fuera del repositorio, en variables de entorno o en el gestor de secretos.
- `VITE_*` es público por definición; ningún secreto puede llevar ese prefijo.
- Acceso mínimo: cada servicio usa su propia credencial y solo los permisos que necesita.
- La autorización se comprueba en el servidor para cada recurso, también en las descargas y en las exportaciones.

## Incidentes

1. Contener: revocar el acceso o el token afectado.
2. Rotar: emitir credenciales nuevas y comprobar que las antiguas no funcionan.
3. Evaluar: qué datos, cuántas personas y durante cuánto tiempo.
4. Notificar según la normativa aplicable.
5. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md` con causa, alcance y medida correctora.

## Límites

Este fichero fija el mínimo verificable, no sustituye una auditoría legal ni una revisión de seguridad. Si el proyecto trata datos de salud, menores o pagos, se añade revisión específica antes de publicar.

## Verificación

- [ ] Existe un inventario de datos: qué se recoge, dónde vive, para qué y cuánto tiempo.
- [ ] Solo se recogen los campos necesarios; ninguno viaja en URL, registros o bundle.
- [ ] La sesión usa cookie `httpOnly` y nada sensible está en `localStorage`.
- [ ] La autorización se comprueba en el servidor.
- [ ] La retención está definida y el borrado se ha probado.
- [ ] Los secretos están fuera del repositorio y se rotan.

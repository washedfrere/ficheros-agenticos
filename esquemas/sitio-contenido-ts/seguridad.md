# Seguridad

Qué decide: qué se publica, qué terceros se cargan, qué datos se recogen y qué cabeceras protegen el sitio. Un sitio estático no tiene servidor propio, pero sí contenido, formularios, analítica y dependencias; cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Artículos, páginas, imágenes | Se publica con revisión |
| Interno | Borradores, notas de edición | No se despliega (`borrador: true`) |
| Personal | Correo de contacto, mensajes de formulario | Minimizar, avisar y definir retención |
| Sensible | Credenciales, claves de API, datos de pago | Nunca en el sitio ni en el repositorio |

Ante la duda, se trata como sensible.

## Principios

1. **Minimizar:** solo se recogen los datos necesarios para responder.
2. **No exponer:** nada sensible en el HTML, el JS, las URLs ni el repositorio.
3. **Consentir:** analítica y terceros se cargan tras una acción o consentimiento.
4. **Caducar:** los mensajes y datos de formulario tienen plazo.
5. **Revisar:** el contenido se publica con revisión; un borrador no se filtra.

## Secretos

- Un sitio estático no guarda secretos: todo lo que llega al navegador es público. No se incluyen claves privadas, tokens de API ni credenciales.
- Las variables públicas se documentan con el prefijo que exige el generador (`PUBLIC_` en Astro) y `.env.example`; `.env` está ignorado.
- Las claves de servicios de formularios o analítica se gestionan en el proveedor; si una clave debe ser secreta, no se pone en el cliente.
- Si un secreto se ha commiteado, se considera comprometido: se rota y se revisa el historial.

## Contenido y MDX

- El contenido lo escriben personas del proyecto; no se renderiza HTML de terceros sin revisión.
- `set:html` solo se usa con contenido propio y saneado; nunca con datos de una API o de un formulario.
- MDX no ejecuta código de un artículo sin revisión; los componentes permitidos están en una lista.
- Los enlaces externos usan `rel="noopener noreferrer"` y se revisan antes de publicar.
- Las imágenes y los ficheros tienen derechos y atribución; no se publica contenido de terceros sin permiso.
- Los borradores se excluyen del build de producción; no se confía solo en ocultarlos con CSS.

## Formularios y datos personales

- Los formularios se envían a un proveedor con HTTPS; nunca a una URL con datos personales en la query.
- Se recogen solo los campos necesarios; el correo es el mínimo para responder.
- Antes de enviar se muestra la finalidad y el enlace a la política de privacidad; si se usa para marketing, consentimiento explícito.
- El proveedor debe permitir borrado y tener retención definida; se documenta en la política.
- No se registran mensajes completos en analítica ni en el frontend.
- La protección antispam no debe enviar datos a terceros sin aviso.

## Terceros y cabeceras

- Analítica, mapas, vídeos y fuentes externas se cargan tras consentimiento o con click-to-load; nada de rastreadores antes de la decisión.
- Preferir autoalojado: fuentes, iconos y scripts propios antes que CDN.
- Cabeceras en el hosting: `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Referrer-Policy` y `Permissions-Policy`.
- La CSP permite solo los orígenes necesarios; si se añade un tercero, se revisa la política.
- `frame-ancestors` limita el embebido del sitio si no se necesita.
- Los enlaces externos no abren ventanas sin `noopener`.

## Dependencias y cadena de suministro

- `pnpm-lock.yaml` se versiona; la CI instala con `--frozen-lockfile`.
- `pnpm audit` sin vulnerabilidades altas ni críticas antes de publicar.
- Los scripts de `postinstall` se revisan; una dependencia nueva no se instala con scripts sin mirar.
- Las GitHub Actions se fijan a una versión mayor estable; no se usan acciones sin mantenimiento.
- El build no ejecuta contenido de los artículos ni comandos de terceros.

## Ejemplo ligero: formulario de contacto

Incorrecto:

```html
<form action="https://api.ejemplo.com/contacto?email=ana@ejemplo.com" method="get">
  <input name="email" />
  <button>Enviar</button>
</form>
```

Correcto:

```html
<form action="https://api.ejemplo.com/contacto" method="post">
  <label for="email">Correo</label>
  <input id="email" name="email" type="email" autocomplete="email" required />
  <p>Usamos tu correo solo para responderte. <a href="/privacidad">Privacidad</a>.</p>
  <button type="submit">Enviar</button>
</form>
```

| Mal | Bien |
|---|---|
| Correo en la URL | Correo en el cuerpo `POST` |
| Analítica antes del consentimiento | Carga tras la decisión |
| `set:html` con datos de API | Contenido propio y saneado |
| Clave privada en el cliente | Secreto en el proveedor |
| Dependencia sin lockfile | Lockfile y auditoría |
| Borrador visible con CSS | Excluido del build |

## Incidentes

1. Contener: retirar la página o el formulario y rotar la clave afectada.
2. Evaluar: qué datos, cuántas personas y durante cuánto tiempo.
3. Notificar según la normativa aplicable.
4. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] No hay secretos en el repositorio ni en el bundle; las variables públicas están documentadas.
- [ ] Los borradores no se publican y el contenido de terceros está revisado.
- [ ] Los formularios usan `POST`, HTTPS y finalidad visible.
- [ ] Analítica y terceros se cargan tras consentimiento.
- [ ] Las cabeceras de seguridad están configuradas en el hosting.
- [ ] `pnpm audit` y el lockfile están al día.
- [ ] `set:html` solo se usa con contenido propio y saneado.

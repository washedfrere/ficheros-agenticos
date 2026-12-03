# Dependencias

Qué decide: qué librerías se permiten, con qué criterio se añade una y dónde viven la configuración y los secretos. El agente tiende a inflar dependencias; esta es la barrera explícita.

## Política por defecto

Sin dependencias de runtime salvo justificación. Primero la plataforma (`fetch`, `Intl`, `crypto.randomUUID`, `structuredClone`), después la biblioteca estándar y solo entonces un paquete externo.

| Ámbito | Permitido sin justificar |
|---|---|
| Runtime | Ninguno |
| Desarrollo | `typescript`, `vite`, `vitest`, `eslint`, `prettier`, `typescript-eslint` |
| Interfaz | Nada por defecto: el tema Olivar es CSS propio |

Cualquier otra dependencia entra por el procedimiento de alta.

## Procedimiento de alta

1. Comprobar que la plataforma o la biblioteca estándar no lo cubren.
2. Abrir un *pull request* con el problema, las alternativas descartadas, el tamaño, la licencia y la auditoría.
3. Añadir la dependencia a la tabla de aprobadas de este fichero.
4. Instalar con versión exacta y commitear el lockfile.

Criterios mínimos, todos obligatorios:

| Criterio | Umbral |
|---|---|
| Mantenimiento | Release en los últimos 12 meses y más de un mantenedor |
| Licencia | MIT, ISC, Apache-2.0 o BSD; GPL y AGPL solo con aprobación escrita |
| Tamaño | ≤ 20 kB gzip si es una utilidad de runtime |
| Dependencias transitivas | ≤ 5 directas |
| Seguridad | `pnpm audit` sin vulnerabilidades altas ni críticas |
| Tipos | Tipos incluidos o `@types` mantenidos |

## Dependencias aprobadas

Se amplía solo por el procedimiento anterior. Una fila, una dependencia y su motivo.

| Paquete | Ámbito | Motivo |
|---|---|---|
| `typescript` | Desarrollo | Lenguaje y comprobación de tipos |
| `vite` | Desarrollo | Servidor de desarrollo y empaquetado |
| `vitest` | Desarrollo | Pruebas unitarias e integración |
| `eslint` + `typescript-eslint` | Desarrollo | Reglas verificables |
| `prettier` | Desarrollo | Formato único |

## Sustituibles

No se instalan sin justificación: la plataforma ya lo resuelve.

| Paquete | Sustituto |
|---|---|
| `lodash` | Métodos nativos de array y objeto |
| `moment` | `Intl.DateTimeFormat` o `Temporal` |
| `axios` | `fetch` envuelto en `infraestructura/http.ts` |
| `uuid` | `crypto.randomUUID()` |
| `dotenv` | `import.meta.env` en el cliente; entorno del proceso en el servidor |
| `jquery` | DOM nativo |
| `classnames` | Plantilla de cadena con condicionales |

## Versiones y actualizaciones

- El lockfile (`pnpm-lock.yaml`) se versiona siempre; la CI instala con `--frozen-lockfile`.
- Versiones exactas en `dependencies`; en `devDependencies` se permite `^`.
- Parches de seguridad en 7 días, versiones menores una vez al mes y mayores con *pull request* y pruebas.
- `pnpm outdated` y `pnpm audit` se revisan antes de cada entrega.

## Configuración

- `.env.example` se versiona con nombres, comentarios y valores de ejemplo inocuos; nunca con valores reales.
- `.env` y sus variantes locales están en `.gitignore`.
- La configuración se valida al arrancar; si falta una variable obligatoria, la aplicación no inicia.
- Los valores por defecto se documentan en `.env.example`, no se esconden en el código.
- En el cliente, **todo lo que empieza por `VITE_` es público**: acaba en el bundle. Los secretos viven solo en el servidor.

## Secretos

- Nunca en el código, en el repositorio ni en el historial de Git.
- Si un secreto se ha commiteado, se considera comprometido: se rota y se revisan los accesos. Borrarlo del último commit no basta.
- Cada secreto tiene un responsable y una fecha de rotación.
- Las claves se pasan por variables de entorno o por el gestor de secretos del despliegue, nunca por un fichero versionado.

## Ejemplo

Incorrecto: instalar `moment` para mostrar una fecha.

```ts
import moment from 'moment'

const fecha = moment(tarea.creadaEn).format('DD/MM/YYYY')
```

Correcto: usar la plataforma.

```ts
const fecha = new Intl.DateTimeFormat('es-ES', { dateStyle: 'short' }).format(tarea.creadaEn)
```

Incorrecto: añadir `axios` para tres llamadas.

Correcto: un envoltorio de `fetch` en `src/infraestructura/http.ts`, con errores tipados y un único punto de configuración.

## Verificación

- [ ] Toda dependencia nueva está en la tabla de aprobadas, con licencia y auditoría.
- [ ] Ninguna dependencia sustituible se ha instalado sin justificación.
- [ ] El lockfile está commiteado y la instalación usa `--frozen-lockfile`.
- [ ] `.env.example` no contiene valores reales y `.env` está ignorado.
- [ ] Ningún secreto aparece en el código, en los tests ni en el historial.

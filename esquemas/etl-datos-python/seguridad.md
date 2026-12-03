# Seguridad

Qué decide: qué datos entran, dónde se guardan, quién puede leerlos y qué se registra. Un pipeline copia datos de un sistema a otro; un error de permisos o de retención se propaga a todo el almacén. Cuando hay conflicto, este documento prevalece sobre las reglas técnicas.

## Clasificación

| Nivel | Ejemplos | Regla |
|---|---|---|
| Público | Catálogo, datos agregados sin identificadores | Sin restricción |
| Interno | Métricas, claves de lote, rutas | Acceso del equipo |
| Personal | Correo, teléfono, nombre, IP, historial | Minimizar, cifrar y definir retención |
| Sensible | Salud, pago, credenciales, menores | No se copia sin base legal y revisión |

Ante la duda, se trata como sensible.

## Principios

1. **Minimizar:** solo se extraen las columnas necesarias para la pregunta.
2. **Finalidad:** cada tabla tiene un uso declarado; reutilizarla exige revisión.
3. **No exponer:** nada sensible en logs, mensajes de error, nombres de fichero ni cuarentena visible.
4. **Caducar:** cada capa tiene retención y el borrado se prueba.
5. **Revocar:** un secreto expuesto se rota; no se confía en borrarlo del último commit.

## Accesos y secretos

- Las credenciales de la fuente y del almacén viven en el gestor de secretos o en variables del entorno; nunca en `config/pipeline.toml`, en el código ni en el repositorio.
- Cada pipeline tiene su credencial y solo los permisos que necesita: lectura de la fuente, escritura de su prefijo de destino.
- El acceso a S3 se limita por bucket y prefijo; el de la base de datos, por esquema y tabla.
- El token de la API se rota y se revisa si aparece en un log.
- La configuración se valida al arrancar; si falta un secreto, falla con `2` sin volcar el valor.

## Datos personales

- Solo se extraen las columnas necesarias; una tabla de clientes no incluye el historial completo si no se usa.
- Los datos personales se cifran en tránsito (TLS) y en reposo (cifrado del almacén o del volumen).
- La capa bronce puede contener el dato original; se restringe el acceso y se define retención.
- La capa plata y oro minimizan: se enmascaran, se agregan o se eliminan columnas que no se necesitan.
- La cuarentena no se publica con datos personales; se guarda con acceso restringido o se redacta.
- Los logs registran el recuento y el identificador de lote, nunca el correo, el nombre ni el contenido de la fila.
- El borrado de un usuario se propaga a las capas y se prueba; no basta con borrar la tabla de origen.

## Escritura y acciones destructivas

- Una ejecución escribe solo su partición; no borra el resto de la tabla.
- Un `DROP`, `TRUNCATE` o `DELETE` masivo tiene guarda: límite de filas, copia previa y confirmación explícita.
- La escritura es atómica: directorio temporal y renombrado, o transacción en el almacén.
- No se sobrescribe una tabla de oro sin una migración y una prueba de reconstrucción desde plata.
- Los permisos de escritura se limitan al prefijo de la tabla; un pipeline no escribe en el prefijo de otro.

## Fuentes externas

- Los datos de una API se validan contra el contrato antes de transformarlos.
- Las llamadas usan timeout, TLS y reintentos acotados; no se aceptan redirecciones a dominios arbitrarios.
- Los ficheros de entrada se validan por tipo y tamaño; no se descomprimen sin límite.
- Un CSV no se interpreta como código ni se evalúa; se lee con `dtype` y `parse_dates` explícitos.
- Las rutas de entrada se resuelven y se limitan al directorio permitido.

## DuckDB y Parquet

- Las consultas son parametrizadas; prohibido concatenar una ruta o un valor del usuario.
- DuckDB se ejecuta sobre ficheros controlados; no se abre una base de datos de origen arbitraria.
- Los ficheros Parquet temporales se crean con permisos `0600` y se borran en `finally`.
- En Windows, se usan ACL del perfil y se evita escribir en carpetas compartidas.
- El almacén local de desarrollo no contiene datos reales; se usan fixtures sintéticos.

## Retención

| Capa | Retención | Acción |
|---|---|---|
| Bronce | 90 días | Borrar particiones antiguas |
| Plata | 1 año | Borrar o anonimizar |
| Oro | Según contrato | Revisar y borrar |
| Cuarentena | 30 días | Borrar |
| Logs | 30 días | Rotar |

Los plazos se ajustan a la normativa y al contrato; el pipeline registra la fecha de cada partición.

## Ejemplo ligero: cargar clientes

Incorrecto:

```python
def cargar(clientes: pd.DataFrame) -> None:
    print(clientes.head())
    clientes.to_parquet("datos/oro/clientes.parquet")
```

Correcto:

```python
def cargar(clientes: pd.DataFrame, particion: str) -> None:
    """Escribe la partición de clientes minimizando columnas personales."""
    columnas = ["cliente_id", "pais", "alta_en"]
    escribir_particion(clientes[columnas], "datos/oro/clientes", particion)
    registro.info("carga.fin", tabla="clientes", filas=len(clientes))
```

| Mal | Bien |
|---|---|
| Correo en el log | Recuento e identificador de lote |
| Copiar todas las columnas | Solo las necesarias |
| Borrar la tabla entera | Sobrescribir la partición |
| Secreto en el TOML | Variable de entorno o gestor |
| Cuarentena pública con datos | Acceso restringido o redacción |

## Incidentes

1. Contener: revocar credenciales y detener el pipeline.
2. Evaluar: qué tablas, qué personas y durante cuánto tiempo.
3. Borrar o anonimizar las copias afectadas.
4. Documentar en `docs/incidentes/AAAA-MM-DD-titulo.md`.

## Límites

Este documento fija el mínimo verificable, no sustituye una auditoría de seguridad ni una revisión legal.

## Verificación

- [ ] Las credenciales están fuera del repositorio y del TOML.
- [ ] Cada pipeline tiene permisos mínimos sobre fuente y destino.
- [ ] Solo se extraen las columnas necesarias y las capas minimizan.
- [ ] Los logs y la cuarentena no exponen datos personales.
- [ ] Las escrituras son atómicas y las acciones destructivas tienen guarda.
- [ ] La retención está definida y el borrado se ha probado.
- [ ] Las consultas y las rutas están parametrizadas y limitadas.

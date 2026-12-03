# Entrega

Qué decide: qué reporta el agente al terminar y cómo demuestra que el trabajo cumple el marco. Una tarea no está terminada hasta que el informe está completo.

## Cuándo

Toda tarea que crea, modifica o elimina código, configuración o documentación del proyecto. No se redacta para preguntas, exploraciones ni revisiones sin cambios.

## Formato

Un bloque Markdown de 20 líneas como máximo, sin código completo ni narración de pasos. Se copia en la respuesta final; no se crea un fichero nuevo.

```markdown
## Entrega

- **Resultado:** una frase con lo que ahora funciona.
- **Cambios:** `ruta` — motivo, una línea por fichero.
- **Decisiones:** solo las no obvias, con la alternativa descartada.
- **Comprobaciones:** `comando` → resultado; se pega la última línea.
- **Aceptación:** X/15; los `N/A`, con motivo.
- **Pendiente:** lo que queda fuera o puede fallar.
```

## Reglas

- **Resultado** en una frase, en impersonal y en presente: «Se valida la cantidad…», no «He estado trabajando en…».
- **Cambios** con rutas relativas a la raíz. Si son más de ocho, se agrupan por carpeta.
- **Decisiones** solo las que no se deducen del código: qué se descartó y por qué.
- **Comprobaciones** con comandos reales y su resultado. «Funciona» no es una comprobación.
- **Aceptación** con el recuento exacto de la lista del README. No se declara un punto sin haberlo ejecutado.
- **Pendiente** honesto: lo que falta, lo que puede fallar y lo que no se ha probado. `Ninguno` es una respuesta válida.
- Sin disculpas, sin promesas y sin próximos pasos si no se piden.

## Autoverificación

1. Recorrer la lista de aceptación punto por punto, en el estado final del código.
2. Si un punto falla, se corrige y se repite la comprobación; no se reporta ocultando el fallo.
3. Si un punto no aplica, se marca `N/A` con el motivo en la misma línea.
4. Se pegan los resultados de los comandos, no se resumen de memoria.
5. Si una comprobación no se puede ejecutar (no hay credenciales o no hay entorno), se dice y se explica por qué.

## Ejemplo

```markdown
## Entrega

- **Resultado:** `procesar_pedido` valida el evento y publica el pedido en SQS.
- **Cambios:** `src/funciones/procesar_pedido/handler.py` — entrada; `casos_uso.py` — publicación; `pruebas/unidad/prueba_handler.py` — dos casos.
- **Decisiones:** se valida en el handler y no en el caso de uso para que el dominio reciba un modelo ya comprobado.
- **Comprobaciones:** `uv run pytest` → 24 passed; `uv run ruff check .` → sin errores; `uv run cdk synth` → template generado.
- **Aceptación:** 13/15; `N/A` en interfaz (sin UI) y en datos personales (no aplica).
- **Pendiente:** falta la prueba de humo en la cuenta de AWS; queda para el siguiente PR.
```

## Verificación del informe

- [ ] El resultado cabe en una frase y dice qué funciona.
- [ ] Cada cambio tiene ruta y motivo.
- [ ] Hay al menos un comando con su resultado.
- [ ] El recuento de aceptación coincide con la lista del README.
- [ ] Lo pendiente está declarado, aunque sea «ninguno».

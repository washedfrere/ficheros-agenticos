# Testing

Qué decide: qué se prueba, cómo se estructura una prueba y cuánta cobertura se exige. En una CLI se verifica el dominio, el parser, los comandos y el contrato de terminal por separado, sin depender de una terminal real en la suite principal.

## Pirámide

| Nivel | Proporción | Dónde | Qué cubre |
|---|---|---|---|
| Unidad | La mayoría | `pruebas/unidad/` | Dominio, comandos y parser con dobles |
| Integración | Una minoría | `pruebas/integracion/` | Binario instalado, ficheros temporales y configuración |
| Humo | Opcional | Entorno real | Instalación con `uvx` o `pipx` y un comando completo |

La suite obligatoria es unidad + integración. El humo se ejecuta antes de publicar una versión.

## Qué se prueba

- Las reglas de dominio y sus bordes: cero, negativo, vacío, límite, `None`, duplicado.
- El parser: subcomandos, opciones, valores por defecto, `--help`, `--version` y errores de uso.
- Los comandos: que devuelven el resultado esperado, que no imprimen y que no llaman a `sys.exit`.
- El contrato de terminal: `stdout` solo con el resultado, `stderr` con el diagnóstico.
- Los códigos de salida: `0`, `1`, `2` y `130`.
- `--json`: un objeto válido, sin adornos, con errores en `stderr`.
- La configuración: precedencia `flags > entorno > TOML > defaults` y validación.
- Las operaciones de fichero: lectura, escritura atómica, `--forzar`, rutas fuera del directorio permitido.
- Cada bug, con una prueba que falle antes de arreglarlo y quede después.

## Qué no se prueba

- Los internals de `argparse` ni de la biblioteca estándar.
- El texto exacto de la ayuda, salvo que sea un contrato explícito.
- Los códigos ANSI de color ni el ancho de la terminal.
- Detalles privados: se prueba la API pública, no la función auxiliar.
- El archivo wheel en sí; se prueba el punto de entrada instalado.

## Cobertura mínima

| Ámbito | Líneas | Ramas |
|---|---:|---:|
| `src/<paquete>/dominio/` | 90 % | 85 % |
| `src/<paquete>/comandos/` | 85 % | 80 % |
| `src/` completo | 85 % | 80 % |

Se excluyen `__init__.py`, configuración, `cli.py` y código generado. El umbral se configura en `pyproject.toml` y rompe la CI; no se baja para que pase un *pull request*.

## Estructura de una prueba

- Tres bloques separados por una línea en blanco: preparar, actuar y verificar. Sin comentarios que los anuncien.
- Un comportamiento por prueba; varias aserciones solo si describen el mismo comportamiento.
- Sin condiciones ni bucles dentro de una prueba; para tablas, `pytest.mark.parametrize`.
- Determinista: sin red real, sin reloj real y sin aleatoriedad sin semilla.
- Aislada: cada prueba crea su estado; ninguna depende del orden de ejecución.
- Limpieza después de cada prueba: ficheros temporales, variables de entorno y mocks.
- Datos sintéticos y realistas, nunca datos personales reales (ver `seguridad.md`).

Los constructores de datos viven en `pruebas/apoyo/constructores.py` y parten de valores por defecto:

```python
def crear_linea(**cambios: object) -> Linea:
    datos = {"producto_id": "producto-1", "precio_centimos": 1_000, "cantidad": 1}
    return Linea(**{**datos, **cambios})
```

## Nombres

- Ficheros `prueba_<modulo>.py` en `pruebas/unidad/` o `pruebas/integracion/`.
- Funciones `def prueba_<comportamiento>(...)`.
- Sin números ni nombres técnicos: `prueba_3` es incorrecto.
- Configuración de pytest:

```toml
[tool.pytest.ini_options]
python_files = ["prueba_*.py"]
python_functions = ["prueba_*"]
testpaths = ["pruebas"]
```

## Ejemplo

```python
import pytest

from mi_cli.cli import main


def prueba_devuelve_2_si_falta_el_comando() -> None:
    with pytest.raises(SystemExit) as error:
        main([])

    assert error.value.code == 2


def prueba_devuelve_1_si_el_fichero_no_existe(tmp_path, capsys) -> None:
    codigo = main(["importar", str(tmp_path / "no-existe.csv")])

    assert codigo == 1
    assert "no existe" in capsys.readouterr().err
```

## Integración

- Se invoca el binario instalado con `subprocess.run` y `shell=False`.
- Se usan `tmp_path` y variables de entorno aisladas; no se toca el `$HOME` real.
- Se comprueba el contrato completo: código, `stdout`, `stderr` y ficheros generados.
- La configuración se prueba con un `XDG_CONFIG_HOME` temporal.
- Las pruebas de integración se marcan con `@pytest.mark.integracion` y se pueden excluir en desarrollo.

```python
import subprocess


def prueba_binario_instalado() -> None:
    resultado = subprocess.run(
        ["mi-cli", "--version"],
        capture_output=True,
        text=True,
        check=False,
    )

    assert resultado.returncode == 0
    assert resultado.stdout.strip()
```

## Comandos

```bash
uv run pytest
uv run pytest --cov
uv build
```

La CI ejecuta pruebas, cobertura y `uv build`; un fallo bloquea la fusión.

## Protocolo ante un bug

1. Escribir una prueba que reproduzca el fallo y comprobar que falla.
2. Corregir el código hasta que pase, sin tocar la prueba salvo que la prueba estuviera mal.
3. Ejecutar la suite completa.
4. Dejar la prueba en el repositorio: es la documentación del fallo.

## Verificación

- [ ] Las reglas de dominio y sus bordes tienen prueba.
- [ ] El parser y los comandos tienen prueba de resultado, error y código de salida.
- [ ] El contrato `stdout`/`stderr` tiene prueba.
- [ ] La configuración y las rutas tienen prueba.
- [ ] La cobertura alcanza los umbrales sin exclusiones nuevas.
- [ ] Las pruebas son deterministas y pasan en solitario y en conjunto.

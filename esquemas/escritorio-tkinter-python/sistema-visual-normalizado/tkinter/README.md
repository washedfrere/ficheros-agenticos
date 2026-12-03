# Olivar para Tkinter

Binding mínimo del tema Olivar para aplicaciones de escritorio con `tkinter` y `ttk`. No es una librería de componentes: fija la paleta, la tipografía y los estilos base para que la interfaz no improvise colores.

## Archivos

```text
tkinter/
├─ tema.py                 # paleta, registro de Abel y estilos ttk
├─ README.md
└─ abel/
   ├─ Abel-Regular.ttf     # fuente autoalojada
   └─ LICENCIA.txt         # OFL-1.1
```

## Uso

Copia el contenido de `tkinter/` en `src/<paquete>/interfaz/` y aplica el tema antes de crear widgets:

```python
import tkinter as tk

from interfaz.tema import aplicar_tema

raiz = tk.Tk()
aplicar_tema(raiz)
raiz.mainloop()
```

`aplicar_tema` registra Abel, fija la fuente por defecto y configura el tema `clam` con los estilos de Olivar.

## Fuente

- **Windows:** `tema.py` registra `Abel-Regular.ttf` de forma privada con `AddFontResourceExW`; no requiere instalar la fuente en el sistema.
- **Linux y macOS:** Tk no carga fuentes desde un fichero. Instala `Abel-Regular.ttf` en el sistema o deja que el tema use la familia de respaldo (`Segoe UI` o la del sistema).
- Si Abel no está disponible, el tema funciona con la familia de respaldo (`Segoe UI` en Windows, `Helvetica` en macOS, `DejaVu Sans` en Linux) y mantiene la paleta y las métricas.

## Paleta

Los nombres coinciden con los tokens CSS de Olivar. La fuente de verdad sigue siendo `tokens.css`; `tema.py` es su traducción a Tk.

| Token | Valor | Uso |
|---|---|---|
| `fondo` | `#2f2604` | Fondo de la ventana |
| `superficie_alta` | `#612f19` | Paneles y barras |
| `superficie_honda` | `#211e1c` | Campos y tarjetas |
| `texto` | `#e8f2f8` | Texto principal |
| `texto_suave` | `#c9c8e6` | Texto secundario |
| `acento` | `#7cc4e8` | Foco, selección y enlaces |
| `primario` | `#547854` | Acción principal |
| `peligro_fondo` | `#6b0000` | Acción destructiva |

## Estilos disponibles

| Estilo | Uso |
|---|---|
| `TFrame` | Contenedor sobre el fondo |
| `Panel.TFrame` | Panel elevado |
| `Tarjeta.TFrame` | Tarjeta o pozo |
| `Titulo.TLabel` | Título de pantalla |
| `Subtitulo.TLabel` | Título de sección |
| `Panel.TLabel` / `Tarjeta.TLabel` | Texto sobre panel o tarjeta |
| `TButton` | Botón secundario |
| `Principal.TButton` | Acción principal |
| `Peligro.TButton` | Acción destructiva |
| `TEntry` | Campo de texto |
| `Treeview` | Tabla o lista |
| `TNotebook` / `TNotebook.Tab` | Pestañas |

## Límites de ttk

- `ttk` no soporta esquinas redondeadas ni sombras difusas. Se usan bordes, padding y capas de color; para una forma redondeada hace falta un widget propio con `Canvas`, y entonces se documenta.
- Los colores de los widgets nativos (`Tk` clásico) no se controlan con estilos; se usan widgets `ttk` o se configura el widget explícitamente.
- El foco se marca con `bordercolor` y `focuscolor`; no se elimina el foco.
- Los objetivos táctiles se consiguen con `padding` y altura de fila, no con píxeles fijos.
- En pantallas HiDPI, Tk escala la interfaz; no se fijan tamaños en píxeles absolutos para el texto.

## Reglas

- Ningún color literal fuera de `tema.py`; los widgets usan estilos o `PALETA`.
- Ningún estilo nuevo sin añadirlo a `tema.py` y a este README.
- La fuente se carga una sola vez al arrancar; no se registra en cada ventana.
- El tema no conoce el dominio: no importa modelos ni adaptadores.
- Cualquier cambio visual se hace en el repositorio general, no en la copia del proyecto.

## Licencia

Abel se distribuye bajo SIL Open Font License 1.1. El texto completo está en `abel/LICENCIA.txt`.

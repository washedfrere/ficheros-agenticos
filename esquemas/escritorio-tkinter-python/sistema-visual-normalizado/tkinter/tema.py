"""Qué: tema ttk de Olivar para aplicaciones de escritorio.
Responsabilidad: registrar Abel, exponer la paleta y aplicar estilos ttk.
Depende de: tkinter, ttk y la fuente Abel incluida junto a este módulo.
Notas: ttk no soporta esquinas redondeadas; se compensa con bordes y padding.
"""

from __future__ import annotations

import ctypes
import sys
import tkinter as tk
from pathlib import Path
from tkinter import font as tkfont
from tkinter import ttk

PALETA: dict[str, str] = {
    "fondo": "#2f2604",
    "fondo_2": "#201104",
    "superficie": "#a0865a",
    "superficie_honda": "#211e1c",
    "superficie_hover": "#413c35",
    "superficie_alta": "#612f19",
    "superficie_alta_2": "#603d0b",
    "lienzo": "#4c4834",
    "borde": "#240b28",
    "borde_sutil": "#12142b",
    "texto": "#e8f2f8",
    "texto_suave": "#c9c8e6",
    "texto_deshabilitado": "#40525e",
    "texto_inverso": "#0d1b24",
    "texto_titulo": "#ffffff",
    "acento": "#7cc4e8",
    "exito": "#8fd36a",
    "peligro": "#9e1f36",
    "aviso": "#e8b84b",
    "primario": "#547854",
    "primario_oscuro": "#011e0e",
    "primario_borde": "#004d20",
    "primario_texto": "#eafff3",
    "peligro_fondo": "#6b0000",
    "peligro_borde": "#841f37",
    "peligro_texto": "#ffb3c0",
    "aviso_fondo": "#212c54",
    "aviso_borde": "#4441c8",
    "aviso_texto": "#4ad9d6",
}

FAMILIA_RESPALDO = (
    "Segoe UI"
    if sys.platform == "win32"
    else "Helvetica"
    if sys.platform == "darwin"
    else "DejaVu Sans"
)
TAMANO_CUERPO = 10
TAMANO_SUBTITULO = 14
TAMANO_TITULO = 20
ALTO_FILA = 30
PADDING_BOTON = (22, 11)
PADDING_CAMPO = (10, 8)


def registrar_abel(raiz: tk.Tk) -> str:
    """Registra la fuente Abel incluida y devuelve la familia disponible.

    En Windows se registra de forma privada; en Linux y macOS se usa si ya
    está instalada. Si no aparece, se devuelve la familia de respaldo.
    """
    ruta = Path(__file__).resolve().parent / "abel" / "Abel-Regular.ttf"
    if not ruta.is_file():
        return FAMILIA_RESPALDO

    if sys.platform == "win32":
        gdi32 = ctypes.WinDLL("gdi32")  # type: ignore[attr-defined]  # solo existe en Windows
        gdi32.AddFontResourceExW(str(ruta), 0x10, 0)

    familias = {nombre.lower() for nombre in tkfont.families(raiz)}
    return "Abel" if "abel" in familias else FAMILIA_RESPALDO


def aplicar_tema(raiz: tk.Tk) -> None:
    """Aplica la paleta y los estilos de Olivar a una ventana Tk."""
    familia = registrar_abel(raiz)
    raiz.configure(background=PALETA["fondo"])
    raiz.option_add("*Font", f"{{{familia}}} {TAMANO_CUERPO}")

    estilo = ttk.Style(raiz)
    estilo.theme_use("clam")
    _configurar_estilos(estilo, familia)


def _configurar_estilos(estilo: ttk.Style, familia: str) -> None:
    estilo.configure(
        ".",
        background=PALETA["fondo"],
        foreground=PALETA["texto"],
        font=(familia, TAMANO_CUERPO),
    )
    estilo.configure("TFrame", background=PALETA["fondo"])
    estilo.configure("Panel.TFrame", background=PALETA["superficie_alta"])
    estilo.configure("Tarjeta.TFrame", background=PALETA["superficie_honda"])
    estilo.configure("TLabel", background=PALETA["fondo"], foreground=PALETA["texto"])
    estilo.configure(
        "Panel.TLabel",
        background=PALETA["superficie_alta"],
        foreground=PALETA["texto"],
    )
    estilo.configure(
        "Tarjeta.TLabel",
        background=PALETA["superficie_honda"],
        foreground=PALETA["texto"],
    )
    estilo.configure(
        "Titulo.TLabel",
        background=PALETA["fondo"],
        foreground=PALETA["texto_titulo"],
        font=(familia, TAMANO_TITULO, "bold"),
    )
    estilo.configure(
        "Subtitulo.TLabel",
        background=PALETA["fondo"],
        foreground=PALETA["texto_suave"],
        font=(familia, TAMANO_SUBTITULO, "bold"),
    )
    estilo.configure(
        "TButton",
        padding=PADDING_BOTON,
        borderwidth=1,
        relief="flat",
        background=PALETA["superficie_honda"],
        foreground=PALETA["texto"],
        font=(familia, TAMANO_CUERPO, "bold"),
    )
    estilo.map(
        "TButton",
        background=[
            ("disabled", PALETA["superficie_honda"]),
            ("pressed", PALETA["superficie_alta"]),
            ("active", PALETA["superficie_hover"]),
        ],
        foreground=[("disabled", PALETA["texto_deshabilitado"])],
        bordercolor=[("focus", PALETA["acento"])],
        focuscolor=[("focus", PALETA["acento"])],
    )
    estilo.configure(
        "Principal.TButton",
        background=PALETA["primario"],
        foreground=PALETA["primario_texto"],
        bordercolor=PALETA["primario_borde"],
    )
    estilo.map(
        "Principal.TButton",
        background=[
            ("disabled", PALETA["superficie_honda"]),
            ("pressed", PALETA["primario_oscuro"]),
            ("active", PALETA["primario_oscuro"]),
        ],
        foreground=[("disabled", PALETA["texto_deshabilitado"])],
    )
    estilo.configure(
        "Peligro.TButton",
        background=PALETA["peligro_fondo"],
        foreground=PALETA["peligro_texto"],
        bordercolor=PALETA["peligro_borde"],
    )
    estilo.configure(
        "TEntry",
        fieldbackground=PALETA["superficie_honda"],
        foreground=PALETA["texto"],
        insertcolor=PALETA["texto"],
        bordercolor=PALETA["borde"],
        padding=PADDING_CAMPO,
    )
    estilo.map("TEntry", bordercolor=[("focus", PALETA["acento"])])
    estilo.configure(
        "Treeview",
        background=PALETA["superficie_honda"],
        fieldbackground=PALETA["superficie_honda"],
        foreground=PALETA["texto"],
        bordercolor=PALETA["borde"],
        rowheight=ALTO_FILA,
        font=(familia, TAMANO_CUERPO),
    )
    estilo.configure(
        "Treeview.Heading",
        background=PALETA["superficie_alta"],
        foreground=PALETA["texto_suave"],
        padding=(6, 6),
        font=(familia, TAMANO_CUERPO, "bold"),
    )
    estilo.map(
        "Treeview",
        background=[("selected", PALETA["acento"])],
        foreground=[("selected", PALETA["texto_inverso"])],
    )
    estilo.configure("TNotebook", background=PALETA["fondo"], borderwidth=0)
    estilo.configure(
        "TNotebook.Tab",
        background=PALETA["superficie_honda"],
        foreground=PALETA["texto_suave"],
        padding=(16, 8),
    )
    estilo.map(
        "TNotebook.Tab",
        background=[("selected", PALETA["superficie_alta"])],
        foreground=[("selected", PALETA["texto"])],
    )
    estilo.configure(
        "TCheckbutton",
        background=PALETA["fondo"],
        foreground=PALETA["texto"],
        focuscolor=PALETA["acento"],
    )
    estilo.configure(
        "TScrollbar",
        background=PALETA["superficie_honda"],
        troughcolor=PALETA["fondo_2"],
        bordercolor=PALETA["borde"],
    )

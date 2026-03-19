"""
src/vista/tema.py
=================
Clase Tema  —  Constantes visuales centralizadas.

Paleta de colores, tipografía y dimensiones de la UI.
Todos los widgets importan desde aquí para mantener consistencia.
"""


class Tema:
    """Constantes de diseño para toda la interfaz gráfica."""

    # ── Colores principales ──────────────────────────────────
    FONDO         = "#0f172a"
    PANEL         = "#1e293b"
    PANEL2        = "#162032"
    BORDE         = "#334155"

    ACENTO        = "#6366f1"
    ACENTO2       = "#818cf8"

    TEXTO         = "#f1f5f9"
    TEXTO2        = "#94a3b8"

    VERDE         = "#22c55e"
    AMARILLO      = "#f59e0b"
    ROJO          = "#ef4444"
    AZUL          = "#38bdf8"
    AZUL_BTN      = "#0ea5e9"
    GRIS          = "#475569"

    # ── Tipografía ───────────────────────────────────────────
    F_TITULO      = ("Consolas", 17, "bold")
    F_SUBTITULO   = ("Consolas",  9)
    F_LABEL       = ("Consolas",  9)
    F_LABEL_B     = ("Consolas",  9, "bold")
    F_SECCION     = ("Consolas", 10, "bold")
    F_ENTRY       = ("Consolas", 11)
    F_BOTON       = ("Consolas", 10, "bold")
    F_TREE        = ("Consolas", 10)
    F_TREE_H      = ("Consolas",  9, "bold")
    F_STAT_TIT    = ("Consolas",  8, "bold")
    F_STAT_VAL    = ("Consolas", 22, "bold")
    F_STATUS      = ("Consolas",  9)

    # ── Ventana ──────────────────────────────────────────────
    ANCHO         = 1150
    ALTO          = 700
    MIN_ANCHO     = 950
    MIN_ALTO      = 600

    # ── Opciones de dominio ──────────────────────────────────
    PRIORIDADES   = ["Alta", "Media", "Baja"]
    ESTADOS       = ["Pendiente", "En Progreso", "Resuelta"]

    # ── Mapas de color por valor ─────────────────────────────
    COLOR_PRIORIDAD = {"Alta": ROJO, "Media": AMARILLO, "Baja": VERDE}
    COLOR_ESTADO    = {"Pendiente": AMARILLO, "En Progreso": AZUL, "Resuelta": VERDE}
    TAG_ESTADO      = {"Pendiente": "pendiente", "En Progreso": "progreso", "Resuelta": "resuelta"}

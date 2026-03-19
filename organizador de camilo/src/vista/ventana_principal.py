"""
src/vista/ventana_principal.py
==============================
Clase VentanaPrincipal  —  Construcción y layout de la ventana raíz.

Ensambla header, cuerpo (panel izquierdo + panel derecho)
y barra de estado. No contiene lógica de negocio.
"""

import tkinter as tk
from src.vista.tema           import Tema
from src.vista.widgets        import Widgets
from src.vista.panel_izquierdo import PanelIzquierdo
from src.vista.panel_derecho   import PanelDerecho


class VentanaPrincipal:
    """
    Ventana raíz de la aplicación.

    Construye la estructura visual completa y expone
    los sub-paneles para que el Controlador los conecte.

    Public attributes
    -----------------
    panel_izq : PanelIzquierdo
    panel_der : PanelDerecho
    lbl_status: tk.Label        Barra de estado inferior.
    """

    def __init__(self, root: tk.Tk, callbacks: dict) -> None:
        """
        Args
        ----
        root      : Instancia raíz de Tkinter.
        callbacks : Dict con todas las funciones del Controlador:
                    agregar, editar, eliminar, eliminar_resueltas,
                    on_seleccion, on_buscar.
        """
        self.root = root
        self._callbacks = callbacks

        self._configurar_ventana()
        self._construir_header()
        self._construir_cuerpo()
        self._construir_status_bar()

    # ── Configuración de ventana ─────────────────────────────

    def _configurar_ventana(self) -> None:
        """Propiedades de la ventana raíz y centrado en pantalla."""
        self.root.title("Organizador de Tareas Camilo  —  Listas Simples")
        self.root.geometry(f"{Tema.ANCHO}x{Tema.ALTO}")
        self.root.minsize(Tema.MIN_ANCHO, Tema.MIN_ALTO)
        self.root.configure(bg=Tema.FONDO)
        self.root.resizable(True, True)

        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth()  - Tema.ANCHO) // 2
        y = (self.root.winfo_screenheight() - Tema.ALTO)  // 2
        self.root.geometry(f"{Tema.ANCHO}x{Tema.ALTO}+{x}+{y}")

    # ── Header ───────────────────────────────────────────────

    def _construir_header(self) -> None:
        """Barra de título superior."""
        header = tk.Frame(self.root, bg=Tema.ACENTO, height=64)
        header.pack(fill="x")
        header.pack_propagate(False)

        inner = tk.Frame(header, bg=Tema.ACENTO)
        inner.pack(fill="both", expand=True, padx=20)

        tk.Label(
            inner,
            text="⬡  Organizador de Tareas Camilo",
            font=Tema.F_TITULO, bg=Tema.ACENTO, fg="white",
        ).pack(side="left", pady=14)

        tk.Label(
            inner,
            text="Lista Enlazada Simple  ·  Estructuras de Datos  ·  UCC",
            font=Tema.F_SUBTITULO, bg=Tema.ACENTO, fg="#c7d2fe",
        ).pack(side="right", pady=14)

    # ── Cuerpo ───────────────────────────────────────────────

    def _construir_cuerpo(self) -> None:
        """Contenedor de dos columnas: panel izquierdo + panel derecho."""
        cuerpo = tk.Frame(self.root, bg=Tema.FONDO)
        cuerpo.pack(fill="both", expand=True, padx=16, pady=(0, 0))
        cuerpo.columnconfigure(0, weight=1)
        cuerpo.columnconfigure(1, weight=2)
        cuerpo.rowconfigure(0, weight=1)

        self.panel_izq = PanelIzquierdo(cuerpo, {
            "agregar"           : self._callbacks["agregar"],
            "editar"            : self._callbacks["editar"],
            "eliminar"          : self._callbacks["eliminar"],
            "eliminar_resueltas": self._callbacks["eliminar_resueltas"],
        })

        self.panel_der = PanelDerecho(
            cuerpo,
            callback_seleccion=self._callbacks["on_seleccion"],
            callback_buscar   =self._callbacks["on_buscar"],
        )

    # ── Status bar ───────────────────────────────────────────

    def _construir_status_bar(self) -> None:
        """Barra inferior de estado."""
        bar = tk.Frame(self.root, bg=Tema.PANEL2, height=28)
        bar.pack(fill="x", side="bottom")
        bar.pack_propagate(False)

        self.lbl_status = tk.Label(
            bar, text="Listo.",
            font=Tema.F_STATUS, bg=Tema.PANEL2, fg=Tema.TEXTO2,
        )
        self.lbl_status.pack(side="left", padx=16)

        tk.Label(
            bar,
            text="cabecera → Nodo1 → Nodo2 → ... → NodoN → NULL",
            font=Tema.F_STATUS, bg=Tema.PANEL2, fg=Tema.BORDE,
        ).pack(side="right", padx=16)

    # ── Método utilitario ────────────────────────────────────

    def set_status(self, mensaje: str) -> None:
        """Actualiza el texto de la barra de estado."""
        self.lbl_status.config(text=f"  {mensaje}")

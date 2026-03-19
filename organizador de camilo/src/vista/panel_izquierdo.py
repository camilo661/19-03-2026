"""
src/vista/panel_izquierdo.py
============================
Clase PanelIzquierdo  —  Panel lateral de formularios.

Contiene:
  • Formulario para AGREGAR nueva tarea.
  • Formulario para EDITAR tarea seleccionada.
  • Botones de ELIMINAR tarea y LIMPIAR resueltas.
"""

import tkinter as tk
from src.vista.tema    import Tema
from src.vista.widgets import Widgets


class PanelIzquierdo:
    """
    Panel izquierdo de la ventana principal.

    Expone variables Tkinter públicas que el Controlador
    lee para ejecutar las acciones del usuario.

    Public attributes (variables de formulario)
    -------------------------------------------
    var_tarea         : StringVar  Texto de la nueva tarea.
    var_prioridad     : StringVar  Prioridad seleccionada (radio).
    var_edit_tarea    : StringVar  Texto edición de tarea.
    var_edit_prioridad: StringVar  Prioridad en edición.
    var_edit_estado   : StringVar  Estado en edición.
    entry_tarea       : tk.Entry   Referencia para hacer .focus().
    """

    def __init__(self, parent: tk.Widget, callbacks: dict) -> None:
        """
        Args
        ----
        parent    : Widget contenedor donde se ubica el panel.
        callbacks : Dict con las funciones a llamar:
                    {
                      'agregar'          : Callable,
                      'editar'           : Callable,
                      'eliminar'         : Callable,
                      'eliminar_resueltas': Callable,
                    }
        """
        self._callbacks = callbacks
        self._frame     = tk.Frame(parent, bg=Tema.PANEL)
        self._frame.grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=8)

        # Variables públicas del formulario
        self.var_tarea          = tk.StringVar()
        self.var_prioridad      = tk.StringVar(value="Media")
        self.var_edit_tarea     = tk.StringVar()
        self.var_edit_prioridad = tk.StringVar(value="Media")
        self.var_edit_estado    = tk.StringVar(value="Pendiente")

        self._construir()

    # ── Construcción ─────────────────────────────────────────

    def _construir(self) -> None:
        self._seccion_agregar()
        Widgets.separador(self._frame).pack(fill="x", padx=16, pady=(0, 12))
        self._seccion_editar()

    def _seccion_agregar(self) -> None:
        """Bloque de formulario para agregar tareas."""
        f = self._frame

        Widgets.titulo_seccion(f, "AGREGAR TAREA").pack(anchor="w", padx=16, pady=(16, 2))

        Widgets.label(f, "Descripción de la tarea:").pack(anchor="w", padx=16)

        self.entry_tarea = Widgets.entry(f, self.var_tarea)
        self.entry_tarea.pack(fill="x", padx=16, pady=(4, 10))
        self.entry_tarea.bind("<Return>", lambda _: self._callbacks["agregar"]())

        Widgets.label(f, "Prioridad:").pack(anchor="w", padx=16)

        Widgets.grupo_radio(
            f, self.var_prioridad, Tema.PRIORIDADES, Tema.COLOR_PRIORIDAD
        ).pack(anchor="w", padx=16, pady=(4, 10))

        Widgets.boton(
            f, "＋  AGREGAR TAREA",
            self._callbacks["agregar"], Tema.ACENTO
        ).pack(fill="x", padx=16, pady=(0, 16))

    def _seccion_editar(self) -> None:
        """Bloque de formulario para editar / eliminar tareas."""
        f = self._frame

        Widgets.titulo_seccion(f, "EDITAR TAREA SELECCIONADA").pack(anchor="w", padx=16, pady=(0, 2))

        Widgets.label(f, "Descripción:").pack(anchor="w", padx=16)
        Widgets.entry(f, self.var_edit_tarea).pack(fill="x", padx=16, pady=(4, 8))

        Widgets.label(f, "Estado:").pack(anchor="w", padx=16)
        Widgets.combobox(f, self.var_edit_estado, Tema.ESTADOS).pack(fill="x", padx=16, pady=(4, 8))

        Widgets.label(f, "Prioridad:").pack(anchor="w", padx=16)
        Widgets.combobox(f, self.var_edit_prioridad, Tema.PRIORIDADES).pack(fill="x", padx=16, pady=(4, 12))

        # Botones editar / eliminar (en fila)
        fila = tk.Frame(f, bg=Tema.PANEL)
        fila.pack(fill="x", padx=16, pady=(0, 8))

        Widgets.boton(fila, "✎  GUARDAR",
                      self._callbacks["editar"], Tema.AZUL_BTN
                      ).pack(side="left", fill="x", expand=True, padx=(0, 4))

        Widgets.boton(fila, "✕  ELIMINAR",
                      self._callbacks["eliminar"], Tema.ROJO
                      ).pack(side="left", fill="x", expand=True, padx=(4, 0))

        Widgets.boton(
            f, "🗑  LIMPIAR RESUELTAS",
            self._callbacks["eliminar_resueltas"], Tema.GRIS
        ).pack(fill="x", padx=16, pady=(0, 16))

    # ── Métodos públicos ─────────────────────────────────────

    def limpiar_formulario_edicion(self) -> None:
        """Resetea los campos de edición a sus valores por defecto."""
        self.var_edit_tarea.set("")
        self.var_edit_estado.set("Pendiente")
        self.var_edit_prioridad.set("Media")

    def cargar_en_formulario(self, tarea: str, prioridad: str, estado: str) -> None:
        """Llena los campos de edición con los datos del nodo seleccionado."""
        self.var_edit_tarea.set(tarea)
        self.var_edit_prioridad.set(prioridad)
        self.var_edit_estado.set(estado)

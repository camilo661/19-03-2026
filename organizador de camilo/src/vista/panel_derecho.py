"""
src/vista/panel_derecho.py
==========================
Clase PanelDerecho  —  Panel principal de visualización.

Contiene:
  • Barra de estadísticas (total, pendientes, en progreso, resueltas).
  • Buscador de tareas en tiempo real.
  • Treeview con la lista de tareas enumeradas y punteros.
"""

import tkinter as tk
from tkinter import ttk
from src.vista.tema    import Tema
from src.vista.widgets import Widgets


class PanelDerecho:
    """
    Panel derecho de la ventana principal.

    Expone el Treeview y la variable de búsqueda
    para que el Controlador pueda interactuar con ellos.

    Public attributes
    -----------------
    tree      : ttk.Treeview   Lista de tareas.
    var_buscar: StringVar       Texto del buscador.
    """

    def __init__(self, parent: tk.Widget, callback_seleccion,
                 callback_buscar) -> None:
        """
        Args
        ----
        parent              : Widget contenedor.
        callback_seleccion  : Callable — se dispara al seleccionar una fila.
        callback_buscar     : Callable — se dispara al escribir en el buscador.
        """
        self._callback_seleccion = callback_seleccion
        self._frame = tk.Frame(parent, bg=Tema.PANEL)
        self._frame.grid(row=0, column=1, sticky="nsew", pady=8)

        # Variable pública del buscador
        self.var_buscar = tk.StringVar()
        self.var_buscar.trace_add("write", lambda *_: callback_buscar())

        # Labels de estadísticas (actualizables)
        self._lbl_total      = None
        self._lbl_pendientes = None
        self._lbl_progreso   = None
        self._lbl_resueltas  = None

        self._construir()

    # ── Construcción ─────────────────────────────────────────

    def _construir(self) -> None:
        self._seccion_stats()
        self._seccion_buscador()
        self._seccion_tree()

    def _seccion_stats(self) -> None:
        """Barra de tarjetas de estadísticas."""
        contenedor = tk.Frame(self._frame, bg=Tema.PANEL2)
        contenedor.pack(fill="x", padx=16, pady=16)

        self._lbl_total      = Widgets.tarjeta_stat(contenedor, "TOTAL",       Tema.ACENTO2)
        self._lbl_pendientes = Widgets.tarjeta_stat(contenedor, "PENDIENTES",   Tema.AMARILLO)
        self._lbl_progreso   = Widgets.tarjeta_stat(contenedor, "EN PROGRESO",  Tema.AZUL)
        self._lbl_resueltas  = Widgets.tarjeta_stat(contenedor, "RESUELTAS",    Tema.VERDE)

    def _seccion_buscador(self) -> None:
        """Barra de búsqueda con icono."""
        contenedor = tk.Frame(self._frame, bg=Tema.PANEL)
        contenedor.pack(fill="x", padx=16, pady=(0, 8))

        # Icono
        tk.Label(
            contenedor, text="🔍", font=("Consolas", 13),
            bg=Tema.PANEL2, fg=Tema.TEXTO2
        ).pack(side="left", ipadx=6, ipady=4)

        # Entry de búsqueda
        entry_buscar = tk.Entry(
            contenedor, textvariable=self.var_buscar,
            font=Tema.F_ENTRY, bg=Tema.PANEL2, fg=Tema.TEXTO,
            insertbackground=Tema.ACENTO, relief="flat", bd=8,
        )
        entry_buscar.pack(side="left", fill="x", expand=True)

        # Placeholder visual
        entry_buscar.insert(0, "Buscar tarea...")
        entry_buscar.config(fg=Tema.TEXTO2)

        def _on_focus_in(_):
            if entry_buscar.get() == "Buscar tarea...":
                entry_buscar.delete(0, "end")
                entry_buscar.config(fg=Tema.TEXTO)

        def _on_focus_out(_):
            if not entry_buscar.get():
                entry_buscar.insert(0, "Buscar tarea...")
                entry_buscar.config(fg=Tema.TEXTO2)

        entry_buscar.bind("<FocusIn>",  _on_focus_in)
        entry_buscar.bind("<FocusOut>", _on_focus_out)

        # Botón limpiar búsqueda
        tk.Button(
            contenedor, text="✕", command=self._limpiar_busqueda,
            font=("Consolas", 10), bg=Tema.PANEL2, fg=Tema.TEXTO2,
            relief="flat", cursor="hand2", bd=0,
        ).pack(side="left", padx=(4, 0))

        self._entry_buscar = entry_buscar

    def _seccion_tree(self) -> None:
        """Treeview de tareas con scrollbar."""
        # Encabezado
        hdr = tk.Frame(self._frame, bg=Tema.PANEL)
        hdr.pack(fill="x", padx=16, pady=(0, 4))

        Widgets.titulo_seccion(
            hdr, "LISTA DE TAREAS  —  estructura: nodo → siguiente"
        ).pack(side="left")

        # Contenedor del tree
        contenedor = tk.Frame(self._frame, bg=Tema.PANEL)
        contenedor.pack(fill="both", expand=True, padx=16, pady=(0, 16))

        self.tree, scrollbar = Widgets.treeview(contenedor)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self._callback_seleccion)

    # ── Métodos públicos ─────────────────────────────────────

    def actualizar_stats(self, total: int, pendientes: int,
                         progreso: int, resueltas: int) -> None:
        """Actualiza los valores de las tarjetas de estadísticas."""
        self._lbl_total.config(text=str(total))
        self._lbl_pendientes.config(text=str(pendientes))
        self._lbl_progreso.config(text=str(progreso))
        self._lbl_resueltas.config(text=str(resueltas))

    def poblar_tree(self, tareas: list[dict]) -> None:
        """
        Limpia y rellena el Treeview con la lista de tareas.

        Cada fila muestra la numeración correlativa (N°),
        los datos del nodo y el puntero al siguiente.

        Args
        ----
        tareas : Lista de dicts devuelta por ListaEnlazadaSimple.obtener_todas()
                 o buscar_tareas(). Cada dict tiene la clave 'indice' (0-based).
        """
        for item in self.tree.get_children():
            self.tree.delete(item)

        for numero, t in enumerate(tareas, start=1):
            tag = Tema.TAG_ESTADO.get(t["estado"], "pendiente")
            self.tree.insert(
                "", "end",
                values=(
                    numero,                          # N° correlativo
                    t["tarea"],
                    t["prioridad"],
                    t["estado"],
                    f'→ {t["siguiente"]}',
                    t["fecha_creacion"],
                ),
                tags=(tag,),
                # Guardamos el índice real en el iid para recuperarlo
                iid=str(t["indice"]),
            )

    def obtener_indice_seleccionado(self) -> int | None:
        """
        Retorna el índice real (0-based) del nodo seleccionado en el árbol,
        o None si no hay selección.
        """
        seleccion = self.tree.selection()
        if not seleccion:
            return None
        try:
            return int(seleccion[0])
        except ValueError:
            return None

    def texto_busqueda(self) -> str:
        """Retorna el texto actual del buscador (ignora el placeholder)."""
        texto = self.var_buscar.get()
        return "" if texto == "Buscar tarea..." else texto

    def _limpiar_busqueda(self) -> None:
        """Limpia el campo de búsqueda y restaura el placeholder."""
        self.var_buscar.set("")
        self._entry_buscar.delete(0, "end")
        self._entry_buscar.insert(0, "Buscar tarea...")
        self._entry_buscar.config(fg=Tema.TEXTO2)

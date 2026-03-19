"""
src/vista/widgets.py
====================
Clase Widgets  —  Fábrica de componentes visuales reutilizables.

Todos los métodos son estáticos. Reciben un 'parent' de Tkinter
y devuelven el widget ya configurado con el Tema del sistema.
"""

import tkinter as tk
from tkinter import ttk
from src.vista.tema import Tema


class Widgets:
    """Fábrica estática de widgets Tkinter estilizados."""

    # ── Widgets básicos ──────────────────────────────────────

    @staticmethod
    def boton(parent, texto: str, comando, bg: str, fg: str = "white") -> tk.Button:
        """Botón plano con estilo del sistema."""
        return tk.Button(
            parent, text=texto, command=comando,
            font=Tema.F_BOTON, bg=bg, fg=fg,
            activebackground=bg, activeforeground=fg,
            relief="flat", cursor="hand2", pady=8,
        )

    @staticmethod
    def label(parent, texto: str, fuente=None, fg: str = None,
              bg: str = None) -> tk.Label:
        """Etiqueta estilizada."""
        return tk.Label(
            parent, text=texto,
            font=fuente or Tema.F_LABEL,
            bg=bg or Tema.PANEL,
            fg=fg or Tema.TEXTO2,
        )

    @staticmethod
    def titulo_seccion(parent, texto: str, bg: str = None) -> tk.Label:
        """Título de sección en color acento."""
        return tk.Label(
            parent, text=texto,
            font=Tema.F_SECCION,
            bg=bg or Tema.PANEL,
            fg=Tema.ACENTO2,
        )

    @staticmethod
    def separador(parent, bg: str = None) -> tk.Frame:
        """Línea horizontal separadora."""
        return tk.Frame(parent, bg=bg or Tema.BORDE, height=1)

    @staticmethod
    def entry(parent, variable: tk.StringVar, ancho: int = 0) -> tk.Entry:
        """Campo de texto estilizado."""
        kw = dict(
            textvariable=variable,
            font=Tema.F_ENTRY, bg=Tema.PANEL2, fg=Tema.TEXTO,
            insertbackground=Tema.ACENTO, relief="flat", bd=8,
        )
        if ancho:
            kw["width"] = ancho
        return tk.Entry(parent, **kw)

    @staticmethod
    def combobox(parent, variable: tk.StringVar, valores: list) -> ttk.Combobox:
        """Combobox (dropdown) estilizado."""
        st = ttk.Style()
        st.theme_use("clam")
        st.configure(
            "App.TCombobox",
            fieldbackground=Tema.PANEL2, background=Tema.PANEL2,
            foreground=Tema.TEXTO, selectbackground=Tema.ACENTO,
            bordercolor=Tema.BORDE,
        )
        return ttk.Combobox(
            parent, textvariable=variable, values=valores,
            state="readonly", font=Tema.F_ENTRY, style="App.TCombobox",
        )

    @staticmethod
    def grupo_radio(parent, variable: tk.StringVar,
                    opciones: list, colores: dict) -> tk.Frame:
        """Grupo de radio buttons con colores por opción."""
        frame = tk.Frame(parent, bg=Tema.PANEL)
        for op in opciones:
            color = colores.get(op, Tema.TEXTO)
            tk.Radiobutton(
                frame, text=op, variable=variable, value=op,
                font=Tema.F_LABEL_B, bg=Tema.PANEL, fg=color,
                selectcolor=Tema.PANEL2,
                activebackground=Tema.PANEL, activeforeground=color,
            ).pack(side="left", padx=(0, 12))
        return frame

    # ── Widgets compuestos ───────────────────────────────────

    @staticmethod
    def tarjeta_stat(parent, titulo: str, color: str) -> tk.Label:
        """
        Tarjeta de estadística (título + valor grande).

        Returns
        -------
        Label del valor numérico (para actualizarlo desde fuera).
        """
        frame = tk.Frame(parent, bg=Tema.PANEL2)
        frame.pack(side="left", expand=True, fill="both", padx=8, pady=8)

        tk.Label(frame, text=titulo, font=Tema.F_STAT_TIT,
                 bg=Tema.PANEL2, fg=Tema.TEXTO2).pack()

        lbl_valor = tk.Label(frame, text="0", font=Tema.F_STAT_VAL,
                             bg=Tema.PANEL2, fg=color)
        lbl_valor.pack()
        return lbl_valor

    @staticmethod
    def treeview(parent) -> tuple:
        """
        Crea el Treeview principal de tareas con scrollbar.

        Returns
        -------
        (ttk.Treeview, ttk.Scrollbar)
        """
        st = ttk.Style()
        st.configure(
            "App.Treeview",
            background=Tema.PANEL2, foreground=Tema.TEXTO,
            fieldbackground=Tema.PANEL2, rowheight=36, font=Tema.F_TREE,
        )
        st.configure(
            "App.Treeview.Heading",
            background=Tema.ACENTO, foreground="white",
            font=Tema.F_TREE_H, relief="flat",
        )
        st.map("App.Treeview",
               background=[("selected", Tema.ACENTO)],
               foreground=[("selected", "white")])

        COLS = ("num", "tarea", "prioridad", "estado", "siguiente", "fecha")
        HEADS = {
            "num": "N°", "tarea": "Tarea", "prioridad": "Prioridad",
            "estado": "Estado", "siguiente": "→ Siguiente Nodo", "fecha": "Creada",
        }
        ANCHOS = {
            "num": 45, "tarea": 230, "prioridad": 80,
            "estado": 105, "siguiente": 165, "fecha": 130,
        }

        tree = ttk.Treeview(parent, columns=COLS, show="headings",
                            style="App.Treeview", selectmode="browse")

        for col in COLS:
            tree.heading(col, text=HEADS[col])
            tree.column(col, width=ANCHOS[col], minwidth=ANCHOS[col], anchor="center")
        tree.column("tarea",     anchor="w")
        tree.column("siguiente", anchor="w")

        sb = ttk.Scrollbar(parent, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=sb.set)

        # Tags de color por estado
        tree.tag_configure("pendiente", foreground=Tema.AMARILLO)
        tree.tag_configure("progreso",  foreground=Tema.AZUL)
        tree.tag_configure("resuelta",  foreground=Tema.VERDE)

        return tree, sb

"""
src/modelo/nodo.py
==================
Clase Nodo  —  Unidad básica de la Lista Enlazada Simple.

Cada nodo representa UNA tarea pendiente y contiene
un puntero (siguiente) al nodo que le sigue en la cadena.

Estructura visual:
    ┌──────────────────────────────────────┐
    │  tarea  │ prioridad │ estado │ fecha │──► siguiente_nodo
    └──────────────────────────────────────┘
"""

import time


class Nodo:
    """
    Nodo de la Lista Enlazada Simple.

    Attributes
    ----------
    tarea          : str        Descripción de la tarea.
    prioridad      : str        Alta | Media | Baja.
    estado         : str        Pendiente | En Progreso | Resuelta.
    fecha_creacion : str        Timestamp de creación (dd/mm/yyyy HH:MM).
    siguiente      : Nodo|None  Puntero al siguiente nodo de la lista.
    """

    def __init__(self, tarea: str, prioridad: str = "Media", estado: str = "Pendiente") -> None:
        # ── Datos del nodo ────────────────────────────────────
        self.tarea:          str        = tarea
        self.prioridad:      str        = prioridad
        self.estado:         str        = estado
        self.fecha_creacion: str        = time.strftime("%d/%m/%Y %H:%M")

        # ── Puntero al siguiente nodo ─────────────────────────
        self.siguiente: "Nodo | None"   = None

    # ── Representación ───────────────────────────────────────

    def __str__(self) -> str:
        sig = self.siguiente.tarea if self.siguiente else "NULL"
        return (
            f"Nodo(tarea='{self.tarea}', "
            f"prioridad='{self.prioridad}', "
            f"estado='{self.estado}', "
            f"siguiente→'{sig}')"
        )

    def __repr__(self) -> str:
        return self.__str__()

    # ── Métodos públicos ─────────────────────────────────────

    def tiene_siguiente(self) -> bool:
        """Retorna True si existe un nodo siguiente."""
        return self.siguiente is not None

    def como_diccionario(self) -> dict:
        """Exporta los datos del nodo como diccionario."""
        return {
            "tarea"         : self.tarea,
            "prioridad"     : self.prioridad,
            "estado"        : self.estado,
            "fecha_creacion": self.fecha_creacion,
            "siguiente"     : self.siguiente.tarea if self.siguiente else "NULL",
        }

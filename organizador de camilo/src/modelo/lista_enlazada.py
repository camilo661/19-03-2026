"""
src/modelo/lista_enlazada.py
============================
Clase ListaEnlazadaSimple  —  Estructura de datos principal.

Implementa una Lista Enlazada Simple con operaciones
CRUD completas (agregar, editar, eliminar, buscar).

Diagrama:
    cabecera ──► [Nodo1] ──► [Nodo2] ──► ... ──► [NodoN] ──► NULL
"""

from src.modelo.nodo import Nodo


class ListaEnlazadaSimple:
    """
    Lista Enlazada Simple para gestión de tareas.

    Solo almacena el puntero 'cabecera'; todo recorrido
    se realiza siguiendo la cadena de punteros 'siguiente'.

    Attributes
    ----------
    cabecera    : Nodo|None   Puntero al primer nodo (cabeza).
    total_nodos : int         Cantidad total de nodos en la lista.
    """

    def __init__(self) -> None:
        self.cabecera:    Nodo | None = None
        self.total_nodos: int         = 0

    # ═══════════════════════════════════════════════════════
    #   INSERT  —  Inserción
    # ═══════════════════════════════════════════════════════

    def agregar_tarea(self, tarea: str, prioridad: str = "Media") -> Nodo:
        """
        Agrega un nuevo nodo AL FINAL de la lista.

        Proceso:
          1. Crear nuevo Nodo.
          2. Si la lista está vacía → el nodo pasa a ser cabecera.
          3. Si no → recorrer hasta el último nodo y enlazarlo.

        Returns
        -------
        Nodo recién creado.
        """
        nuevo_nodo = Nodo(tarea, prioridad)

        if self.cabecera is None:
            self.cabecera = nuevo_nodo                      # lista vacía
        else:
            nodo_actual = self.cabecera
            while nodo_actual.siguiente is not None:        # llegar al último
                nodo_actual = nodo_actual.siguiente
            nodo_actual.siguiente = nuevo_nodo              # enlazar

        self.total_nodos += 1
        return nuevo_nodo

    # ═══════════════════════════════════════════════════════
    #   UPDATE  —  Actualización
    # ═══════════════════════════════════════════════════════

    def editar_tarea(
        self,
        indice:         int,
        nueva_tarea:    str,
        nueva_prioridad: str,
        nuevo_estado:   str,
    ) -> bool:
        """
        Edita el nodo en la posición 'indice' (base 0).

        Returns
        -------
        True si la edición fue exitosa, False si índice inválido.
        """
        nodo = self._obtener_nodo(indice)
        if nodo is None:
            return False

        nodo.tarea     = nueva_tarea
        nodo.prioridad = nueva_prioridad
        nodo.estado    = nuevo_estado
        return True

    # ═══════════════════════════════════════════════════════
    #   DELETE  —  Eliminación
    # ═══════════════════════════════════════════════════════

    def eliminar_tarea(self, indice: int) -> bool:
        """
        Elimina el nodo en la posición 'indice' (base 0).

        Proceso:
          - Índice 0 → mover cabecera al siguiente.
          - Otro índice → encontrar nodo anterior y re-enlazar,
            saltando el nodo objetivo.

        Returns
        -------
        True si se eliminó, False si índice inválido.
        """
        if self.cabecera is None:
            return False

        if indice == 0:
            self.cabecera = self.cabecera.siguiente
            self.total_nodos -= 1
            return True

        nodo_anterior = self._obtener_nodo(indice - 1)
        if nodo_anterior is None or nodo_anterior.siguiente is None:
            return False

        nodo_a_eliminar          = nodo_anterior.siguiente
        nodo_anterior.siguiente  = nodo_a_eliminar.siguiente   # re-enlazar
        nodo_a_eliminar.siguiente = None                        # desconectar
        self.total_nodos -= 1
        return True

    def eliminar_resueltas(self) -> int:
        """
        Elimina TODOS los nodos cuyo estado sea 'Resuelta'.

        Returns
        -------
        Cantidad de nodos eliminados.
        """
        eliminadas = 0

        # Eliminar desde la cabecera
        while self.cabecera is not None and self.cabecera.estado == "Resuelta":
            self.cabecera = self.cabecera.siguiente
            self.total_nodos -= 1
            eliminadas += 1

        if self.cabecera is None:
            return eliminadas

        # Recorrer el resto
        nodo_actual = self.cabecera
        while nodo_actual.siguiente is not None:
            if nodo_actual.siguiente.estado == "Resuelta":
                nodo_actual.siguiente = nodo_actual.siguiente.siguiente
                self.total_nodos -= 1
                eliminadas += 1
            else:
                nodo_actual = nodo_actual.siguiente

        return eliminadas

    # ═══════════════════════════════════════════════════════
    #   SEARCH  —  Búsqueda
    # ═══════════════════════════════════════════════════════

    def buscar_tareas(self, texto: str) -> list[dict]:
        """
        Busca tareas cuyo nombre contenga 'texto' (sin distinguir mayúsculas).

        Recorre toda la lista y filtra los nodos que coincidan.
        Preserva el índice original de cada nodo en la lista completa.

        Args
        ----
        texto : Cadena de búsqueda.

        Returns
        -------
        Lista de diccionarios con los nodos que coinciden.
        """
        texto       = texto.strip().lower()
        resultados  = []
        nodo_actual = self.cabecera
        indice      = 0

        while nodo_actual is not None:
            if texto in nodo_actual.tarea.lower():
                info           = nodo_actual.como_diccionario()
                info["indice"] = indice
                resultados.append(info)
            nodo_actual = nodo_actual.siguiente
            indice     += 1

        return resultados

    # ═══════════════════════════════════════════════════════
    #   QUERY  —  Consultas internas
    # ═══════════════════════════════════════════════════════

    def _obtener_nodo(self, indice: int) -> "Nodo | None":
        """(Privado) Retorna el nodo en la posición indicada."""
        nodo_actual = self.cabecera
        posicion    = 0

        while nodo_actual is not None:
            if posicion == indice:
                return nodo_actual
            nodo_actual = nodo_actual.siguiente
            posicion   += 1

        return None

    def obtener_todas(self) -> list[dict]:
        """
        Retorna todas las tareas como lista de diccionarios,
        incluyendo el índice de posición en la lista.
        """
        resultado   = []
        nodo_actual = self.cabecera
        indice      = 0

        while nodo_actual is not None:
            info           = nodo_actual.como_diccionario()
            info["indice"] = indice
            resultado.append(info)
            nodo_actual = nodo_actual.siguiente
            indice     += 1

        return resultado

    def contar_por_estado(self) -> dict:
        """Retorna un conteo de nodos agrupados por estado."""
        conteo      = {"Pendiente": 0, "En Progreso": 0, "Resuelta": 0}
        nodo_actual = self.cabecera

        while nodo_actual is not None:
            if nodo_actual.estado in conteo:
                conteo[nodo_actual.estado] += 1
            nodo_actual = nodo_actual.siguiente

        return conteo

    def esta_vacia(self) -> bool:
        """Retorna True si la lista no tiene nodos."""
        return self.cabecera is None

    # ── Representación ──────────────────────────────────────

    def __str__(self) -> str:
        if self.esta_vacia():
            return "cabecera → NULL"
        partes, nodo_actual = [], self.cabecera
        while nodo_actual is not None:
            partes.append(f"[{nodo_actual.tarea}]")
            nodo_actual = nodo_actual.siguiente
        return "cabecera → " + " → ".join(partes) + " → NULL"

    def __len__(self) -> int:
        return self.total_nodos

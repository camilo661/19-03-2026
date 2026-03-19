"""
src/controlador/controlador.py
==============================
Clase Controlador  —  Mediador entre Modelo y Vista.

Recibe eventos de la VentanaPrincipal, valida entradas,
delega operaciones a ListaEnlazadaSimple y ordena
a la Vista que se actualice.

Patrón MVC:
    Vista ──► Controlador ──► Modelo
    Vista ◄── Controlador ◄── Modelo
"""

from tkinter import messagebox
from src.modelo.lista_enlazada   import ListaEnlazadaSimple
from src.vista.ventana_principal import VentanaPrincipal


class Controlador:
    """
    Capa de lógica de negocio y coordinación MVC.

    Attributes
    ----------
    _lista   : ListaEnlazadaSimple   Estructura de datos.
    _ventana : VentanaPrincipal      Referencia a la vista.
    """

    def __init__(self, lista: ListaEnlazadaSimple, ventana: VentanaPrincipal) -> None:
        self._lista   = lista
        self._ventana = ventana

    # ═══════════════════════════════════════════════════════
    #   ACCIONES CRUD
    # ═══════════════════════════════════════════════════════

    def agregar(self) -> None:
        """Valida y agrega una nueva tarea a la lista."""
        izq   = self._ventana.panel_izq
        tarea = izq.var_tarea.get().strip()

        if not tarea:
            messagebox.showwarning("Campo vacío", "Escribe el nombre de la tarea.")
            return

        prioridad = izq.var_prioridad.get()
        nodo      = self._lista.agregar_tarea(tarea, prioridad)

        izq.var_tarea.set("")
        izq.entry_tarea.focus()
        self._refrescar_vista()
        self._ventana.set_status(
            f"✔  Tarea agregada: '{nodo.tarea}'  (Prioridad: {nodo.prioridad})"
        )

    def editar(self) -> None:
        """Valida y edita el nodo actualmente seleccionado."""
        indice = self._ventana.panel_der.obtener_indice_seleccionado()

        if indice is None:
            messagebox.showwarning("Sin selección", "Selecciona una tarea de la lista.")
            return

        izq        = self._ventana.panel_izq
        nueva_tarea = izq.var_edit_tarea.get().strip()

        if not nueva_tarea:
            messagebox.showwarning("Campo vacío", "El nombre de la tarea no puede estar vacío.")
            return

        exito = self._lista.editar_tarea(
            indice,
            nueva_tarea,
            izq.var_edit_prioridad.get(),
            izq.var_edit_estado.get(),
        )

        if exito:
            self._refrescar_vista()
            self._ventana.set_status(f"✔  Tarea #{indice + 1} editada correctamente.")
        else:
            messagebox.showerror("Error", "No se pudo editar la tarea.")

    def eliminar(self) -> None:
        """Confirma y elimina el nodo seleccionado."""
        indice = self._ventana.panel_der.obtener_indice_seleccionado()

        if indice is None:
            messagebox.showwarning("Sin selección", "Selecciona una tarea de la lista.")
            return

        tareas = self._lista.obtener_todas()
        nombre = tareas[indice]["tarea"] if indice < len(tareas) else ""

        if not messagebox.askyesno("Confirmar", f"¿Eliminar la tarea '{nombre}'?"):
            return

        if self._lista.eliminar_tarea(indice):
            self._ventana.panel_izq.limpiar_formulario_edicion()
            self._refrescar_vista()
            self._ventana.set_status(f"🗑  Tarea '{nombre}' eliminada.")
        else:
            messagebox.showerror("Error", "No se pudo eliminar la tarea.")

    def eliminar_resueltas(self) -> None:
        """Confirma y elimina todos los nodos con estado 'Resuelta'."""
        conteo = self._lista.contar_por_estado()["Resuelta"]

        if conteo == 0:
            messagebox.showinfo("Sin resueltas", "No hay tareas resueltas para eliminar.")
            return

        if not messagebox.askyesno(
            "Confirmar",
            f"¿Eliminar las {conteo} tarea(s) con estado 'Resuelta'?"
        ):
            return

        eliminadas = self._lista.eliminar_resueltas()
        self._ventana.panel_izq.limpiar_formulario_edicion()
        self._refrescar_vista()
        self._ventana.set_status(f"🗑  {eliminadas} tarea(s) resueltas eliminadas.")

    # ═══════════════════════════════════════════════════════
    #   EVENTOS DE VISTA
    # ═══════════════════════════════════════════════════════

    def on_seleccion(self, _event=None) -> None:
        """
        Responde a la selección de una fila en el Treeview.
        Carga los datos del nodo en el formulario de edición.
        """
        indice = self._ventana.panel_der.obtener_indice_seleccionado()
        if indice is None:
            return

        tareas = self._lista.obtener_todas()
        if indice >= len(tareas):
            return

        t = tareas[indice]
        self._ventana.panel_izq.cargar_en_formulario(
            t["tarea"], t["prioridad"], t["estado"]
        )
        self._ventana.set_status(
            f"Nodo #{indice + 1} seleccionado  →  siguiente: {t['siguiente']}"
        )

    def on_buscar(self) -> None:
        """
        Responde a cambios en el buscador.
        Filtra la lista y actualiza el Treeview con los resultados.
        """
        texto = self._ventana.panel_der.texto_busqueda()

        if texto:
            resultados = self._lista.buscar_tareas(texto)
            self._ventana.panel_der.poblar_tree(resultados)
            self._ventana.set_status(
                f"🔍  '{texto}'  —  {len(resultados)} resultado(s) encontrado(s)."
            )
        else:
            # Sin texto de búsqueda → mostrar toda la lista
            self._refrescar_vista(actualizar_status=False)
            self._ventana.set_status("Listo.")

    # ═══════════════════════════════════════════════════════
    #   DATOS DE DEMO
    # ═══════════════════════════════════════════════════════

    def cargar_datos_demo(self) -> None:
        """Carga tareas de ejemplo para la primera ejecución."""
        datos = [
            ("Estudiar estructuras de datos — Listas Simples", "Alta"),
            ("Completar taller de Python con tkinter",         "Alta"),
            ("Revisar código de la clase — List Contact",      "Media"),
            ("Preparar exposición de nodos y punteros",        "Media"),
            ("Leer capítulo 3 del libro de algoritmos",        "Baja"),
            ("Investigar diferencias: lista simple vs doble",  "Baja"),
        ]
        for tarea, prioridad in datos:
            self._lista.agregar_tarea(tarea, prioridad)

        # Estados variados para visualizar los colores
        self._lista.editar_tarea(2, "Revisar código de la clase — List Contact", "Media", "Resuelta")
        self._lista.editar_tarea(3, "Preparar exposición de nodos y punteros",   "Media", "En Progreso")

    # ═══════════════════════════════════════════════════════
    #   REFRESCO INTERNO
    # ═══════════════════════════════════════════════════════

    def _refrescar_vista(self, actualizar_status: bool = True) -> None:
        """
        Sincroniza el Treeview y las estadísticas con el estado actual
        de la ListaEnlazadaSimple.
        """
        tareas = self._lista.obtener_todas()
        conteo = self._lista.contar_por_estado()

        self._ventana.panel_der.poblar_tree(tareas)
        self._ventana.panel_der.actualizar_stats(
            total      = self._lista.total_nodos,
            pendientes = conteo["Pendiente"],
            progreso   = conteo["En Progreso"],
            resueltas  = conteo["Resuelta"],
        )

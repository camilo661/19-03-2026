"""
main.py
=======
Punto de entrada  —  Organizador de Tareas Camilo.

Instancia las tres capas del patrón MVC y arranca el loop de eventos.

Flujo de inicio:
    1. Crear ListaEnlazadaSimple  (Modelo)
    2. Crear Controlador          (con callbacks)
    3. Crear VentanaPrincipal     (Vista)
    4. Inyectar Vista en Controlador
    5. Cargar datos demo
    6. Primer refresco de vista
    7. mainloop()

Estructura del proyecto
-----------------------
organizador_tareas_camilo/
│
├── main.py                              ← Punto de entrada
├── README.md                            ← Instrucciones
│
└── src/
    ├── modelo/
    │   ├── nodo.py                      ← Clase Nodo
    │   └── lista_enlazada.py            ← Clase ListaEnlazadaSimple
    │
    ├── vista/
    │   ├── tema.py                      ← Constantes visuales
    │   ├── widgets.py                   ← Fábrica de widgets
    │   ├── panel_izquierdo.py           ← Formularios CRUD
    │   ├── panel_derecho.py             ← Buscador + Treeview
    │   └── ventana_principal.py         ← Ensamblaje de la ventana
    │
    └── controlador/
        └── controlador.py               ← Lógica de negocio MVC
"""

import tkinter as tk

from src.modelo.lista_enlazada    import ListaEnlazadaSimple
from src.controlador.controlador  import Controlador
from src.vista.ventana_principal  import VentanaPrincipal


def main() -> None:
    # ── 1. Modelo ─────────────────────────────────────────────
    lista = ListaEnlazadaSimple()

    # ── 2. Controlador (pre-ventana, callbacks aún sin ventana) ─
    controlador = Controlador.__new__(Controlador)
    controlador._lista = lista

    # ── 3. Vista ──────────────────────────────────────────────
    root = tk.Tk()

    ventana = VentanaPrincipal(root, callbacks={
        "agregar"           : controlador.agregar,
        "editar"            : controlador.editar,
        "eliminar"          : controlador.eliminar,
        "eliminar_resueltas": controlador.eliminar_resueltas,
        "on_seleccion"      : controlador.on_seleccion,
        "on_buscar"         : controlador.on_buscar,
    })

    # ── 4. Inyectar Vista en Controlador ──────────────────────
    controlador._ventana = ventana

    # ── 5. Datos demo + primer refresco ──────────────────────
    controlador.cargar_datos_demo()
    controlador._refrescar_vista()
    ventana.set_status("Sistema listo.  Selecciona una tarea o agrega una nueva.")

    # ── 6. Loop de eventos ────────────────────────────────────
    root.mainloop()


if __name__ == "__main__":
    main()

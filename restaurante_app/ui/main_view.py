import tkinter as tk
from tkinter import ttk

from modelos.usuario import Usuario
from servicios.restaurante_servicio import RestauranteServicio


class MainView(ttk.Frame):
    def __init__(self, contenedor: tk.Widget, restaurante_servicio: RestauranteServicio,
                 usuario_activo: Usuario, al_cerrar_sesion) -> None:
        super().__init__(contenedor, padding=15)
        self.restaurante_servicio = restaurante_servicio
        self.usuario_activo = usuario_activo
        self.al_cerrar_sesion = al_cerrar_sesion

        encabezado = ttk.Frame(self)
        encabezado.pack(fill="x", pady=(0, 10))
        ttk.Label(
            encabezado, text=f"Bienvenido, {self.usuario_activo.nombre}", font=("Segoe UI", 13, "bold")
        ).pack(side="left")
        ttk.Button(encabezado, text="Cerrar sesión", command=self.al_cerrar_sesion).pack(side="right")

        opciones = ttk.Frame(self)
        opciones.pack(fill="x", pady=(0, 10))
        ttk.Button(opciones, text="Productos", command=self._mostrar_productos).pack(side="left", padx=5)
        ttk.Button(opciones, text="Usuarios", command=self._mostrar_usuarios).pack(side="left", padx=5)
        ttk.Button(opciones, text="Ventas (pendiente)", command=self._mostrar_ventas_pendiente).pack(
            side="left", padx=5
        )

        self.lista = tk.Listbox(self, width=60, height=15)
        self.lista.pack(fill="both", expand=True)

        self._mostrar_productos()

    def _limpiar_lista(self) -> None:
        self.lista.delete(0, tk.END)

    def _mostrar_productos(self) -> None:
        self._limpiar_lista()
        productos = self.restaurante_servicio.listar_productos()
        if not productos:
            self.lista.insert(tk.END, "No hay productos registrados.")
        for producto in productos:
            self.lista.insert(tk.END, str(producto))

    def _mostrar_usuarios(self) -> None:
        self._limpiar_lista()
        usuarios = self.restaurante_servicio.listar_usuarios()
        if not usuarios:
            self.lista.insert(tk.END, "No hay usuarios registrados.")
        for usuario in usuarios:
            self.lista.insert(tk.END, str(usuario))

    def _mostrar_ventas_pendiente(self) -> None:
        self._limpiar_lista()
        self.lista.insert(tk.END, "La gestión de ventas se incorporará en una próxima semana.")

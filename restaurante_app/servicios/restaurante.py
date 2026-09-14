from typing import List, Optional, Dict

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class Restaurante:
    def __init__(self, productos_iniciales: Optional[List[Producto]] = None,
                 usuarios_iniciales: Optional[List[Usuario]] = None,
                 ventas_iniciales: Optional[List[Venta]] = None) -> None:
        # Listas principales: se usan para recorrer, listar y persistir.
        self._productos = list(productos_iniciales) if productos_iniciales else []
        self._usuarios = list(usuarios_iniciales) if usuarios_iniciales else []
        self._ventas = list(ventas_iniciales) if ventas_iniciales else []

        # Índices en memoria: se usan para búsquedas por clave sin recorrer las listas.
        self._indice_productos: Dict[int, Producto] = {}
        self._indice_usuarios: Dict[int, Usuario] = {}
        self._ventas_por_usuario: Dict[int, List[Venta]] = {}
        self._reconstruir_indices()

    def _reconstruir_indices(self) -> None:
        self._indice_productos = {p.id_producto: p for p in self._productos}
        self._indice_usuarios = {u.id_usuario: u for u in self._usuarios}

        self._ventas_por_usuario = {}
        for venta in self._ventas:
            self._ventas_por_usuario.setdefault(venta.usuario_id, []).append(venta)

    # ---------------- Productos ----------------
    def obtener_productos(self) -> List[Producto]:
        return list(self._productos)

    def buscar_producto(self, id_producto: int) -> Optional[Producto]:
        return self._indice_productos.get(id_producto)

    def buscar_por_nombre(self, nombre: str) -> List[Producto]:
        texto = nombre.strip().lower()
        return [p for p in self._productos if texto in p.nombre.lower()]

    def registrar_producto(self, producto: Producto) -> bool:
        if producto.id_producto in self._indice_productos:
            raise ValueError(f"Ya existe un producto con el id {producto.id_producto}.")
        self._productos.append(producto)
        self._indice_productos[producto.id_producto] = producto
        return True

    def actualizar_producto(self, id_producto: int, nombre: Optional[str] = None,
                             precio: Optional[float] = None, categoria: Optional[str] = None,
                             disponible: Optional[bool] = None, stock: Optional[int] = None) -> bool:
        producto = self.buscar_producto(id_producto)
        if producto is None:
            raise ValueError(f"No existe un producto con el id {id_producto}.")

        actualizado = Producto(
            id_producto=producto.id_producto,
            nombre=nombre if nombre is not None else producto.nombre,
            precio=precio if precio is not None else producto.precio,
            categoria=categoria if categoria is not None else producto.categoria,
            disponible=disponible if disponible is not None else producto.disponible,
            stock=stock if stock is not None else producto.stock,
        )

        indice_lista = self._productos.index(producto)
        self._productos[indice_lista] = actualizado
        self._indice_productos[actualizado.id_producto] = actualizado
        return True

    def eliminar_producto(self, id_producto: int) -> bool:
        producto = self.buscar_producto(id_producto)
        if producto is None:
            raise ValueError(f"No existe un producto con el id {id_producto}.")
        self._productos.remove(producto)
        del self._indice_productos[id_producto]
        return True

    # ---------------- Usuarios ----------------
    def obtener_usuarios(self) -> List[Usuario]:
        return list(self._usuarios)

    def buscar_usuario(self, id_usuario: int) -> Optional[Usuario]:
        return self._indice_usuarios.get(id_usuario)

    def registrar_usuario(self, usuario: Usuario) -> bool:
        if usuario.id_usuario in self._indice_usuarios:
            raise ValueError(f"Ya existe un usuario con el id {usuario.id_usuario}.")
        self._usuarios.append(usuario)
        self._indice_usuarios[usuario.id_usuario] = usuario
        return True

    def eliminar_usuario(self, id_usuario: int) -> bool:
        usuario = self.buscar_usuario(id_usuario)
        if usuario is None:
            raise ValueError(f"No existe un usuario con el id {id_usuario}.")
        self._usuarios.remove(usuario)
        del self._indice_usuarios[id_usuario]
        return True

    # ---------------- Ventas ----------------
    def vender_producto(self, id_producto: int, id_usuario: int, cantidad: int) -> Venta:
        usuario = self.buscar_usuario(id_usuario)
        if usuario is None:
            raise ValueError(f"No existe un usuario con el id {id_usuario}.")

        producto = self.buscar_producto(id_producto)
        if producto is None:
            raise ValueError(f"No existe un producto con el id {id_producto}.")

        producto.vender(cantidad)  # valida cantidad > 0 y stock suficiente

        venta = Venta(usuario.id_usuario, producto.id_producto, cantidad)
        self._ventas.append(venta)
        self._ventas_por_usuario.setdefault(venta.usuario_id, []).append(venta)
        return venta

    def obtener_ventas(self) -> List[Venta]:
        return list(self._ventas)

    def ventas_por_usuario(self, id_usuario: int) -> List[Venta]:
        return list(self._ventas_por_usuario.get(id_usuario, []))

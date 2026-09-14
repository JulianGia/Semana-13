from typing import List, Optional

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.archivo_servicio import ArchivoServicio


class RestauranteServicio:
    def __init__(self, archivo_servicio: ArchivoServicio) -> None:
        self._productos: List[Producto] = archivo_servicio.cargar_productos()
        self._usuarios: List[Usuario] = archivo_servicio.cargar_usuarios()

    def validar_acceso(self, usuario: str, contrasena: str) -> Optional[Usuario]:
        for u in self._usuarios:
            if u.usuario == usuario and u.contrasena == contrasena:
                return u
        return None

    def listar_productos(self) -> List[Producto]:
        return list(self._productos)

    def listar_usuarios(self) -> List[Usuario]:
        return list(self._usuarios)

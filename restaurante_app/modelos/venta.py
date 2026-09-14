from typing import Dict, Any


class Venta:
    def __init__(self, usuario_id: int, producto_codigo: int, cantidad: int) -> None:
        self.usuario_id = usuario_id
        self.producto_codigo = producto_codigo
        self.cantidad = self._validar_cantidad(cantidad)

    @staticmethod
    def _validar_cantidad(cantidad: int) -> int:
        try:
            valor = int(cantidad)
        except (TypeError, ValueError):
            raise ValueError("La cantidad debe ser un número entero.")
        if valor <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        return valor

    def a_diccionario(self) -> Dict[str, Any]:
        return {
            "usuario_id": self.usuario_id,
            "producto_codigo": self.producto_codigo,
            "cantidad": self.cantidad,
        }

    @classmethod
    def desde_diccionario(cls, datos: Dict[str, Any]) -> "Venta":
        return cls(
            usuario_id=datos["usuario_id"],
            producto_codigo=datos["producto_codigo"],
            cantidad=datos["cantidad"],
        )

    def __str__(self) -> str:
        return f"Usuario {self.usuario_id} compró {self.cantidad} de producto {self.producto_codigo}"

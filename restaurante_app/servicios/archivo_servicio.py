import json
import os
from typing import List

from modelos.producto import Producto
from modelos.usuario import Usuario


class ArchivoServicio:
    def __init__(self, carpeta_datos: str = "datos") -> None:
        self.carpeta_datos = carpeta_datos
        self.ruta_productos = os.path.join(self.carpeta_datos, "productos.json")
        self.ruta_usuarios = os.path.join(self.carpeta_datos, "usuarios.json")

    def _leer_json(self, ruta: str) -> list:
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                contenido = json.load(archivo)
        except FileNotFoundError:
            print(f"No se encontró {ruta}, se inicia con la lista vacía.")
            return []
        except json.JSONDecodeError:
            print(f"El archivo {ruta} no tiene un formato válido, se ignora su contenido.")
            return []
        except PermissionError:
            print(f"No hay permisos para leer {ruta}.")
            return []

        if not isinstance(contenido, list):
            print(f"El contenido de {ruta} no es una lista válida.")
            return []
        return contenido

    def cargar_productos(self) -> List[Producto]:
        productos: List[Producto] = []
        for registro in self._leer_json(self.ruta_productos):
            try:
                productos.append(Producto.desde_diccionario(registro))
            except KeyError as error:
                print(f"Se omitió un producto por faltar la clave {error}.")
            except ValueError as error:
                print(f"Se omitió un producto inválido: {error}")
        return productos

    def cargar_usuarios(self) -> List[Usuario]:
        usuarios: List[Usuario] = []
        for registro in self._leer_json(self.ruta_usuarios):
            try:
                usuarios.append(Usuario.desde_diccionario(registro))
            except KeyError as error:
                print(f"Se omitió un usuario por faltar la clave {error}.")
            except ValueError as error:
                print(f"Se omitió un usuario inválido: {error}")
        return usuarios

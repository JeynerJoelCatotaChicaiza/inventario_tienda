# Clase Inventario: gestiona una lista de productos.
# Incluye funciones para agregar, eliminar, actualizar, buscar y mostrar.

from producto import Producto


class Inventario:
    def __init__(self):
        # Lista donde guardaremos objetos Producto
        self.productos = []

    def id_existe(self, id_producto):
        # Recorre la lista y verifica si ya existe el ID
        for p in self.productos:
            if p.get_id() == id_producto:
                return True
        return False

    def agregar_producto(self, producto):
        # Validamos que el ID sea único
        if self.id_existe(producto.get_id()):
            return False
        self.productos.append(producto)
        return True

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                return True
        return False

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        # Busca el producto y actualiza cantidad y/o precio si se envían
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                return True
        return False

    def buscar_por_nombre(self, texto):
        # Busca productos que contengan el texto en el nombre (sin importar mayúsculas)
        texto = texto.lower()
        resultados = []

        for p in self.productos:
            if texto in p.get_nombre().lower():
                resultados.append(p)

        return resultados

    def mostrar_todos(self):
        return self.productos

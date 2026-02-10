# Menú interactivo para gestionar el inventario en consola.

from inventario import Inventario
from producto import Producto


def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("❌ Error: Debes ingresar un número entero.")


def pedir_float(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("❌ Error: Debes ingresar un número válido (decimal).")


def mostrar_menu():
    print("\n" + "=" * 45)
    print("📦 SISTEMA DE GESTIÓN DE INVENTARIOS")
    print("=" * 45)
    print("1. Añadir producto")
    print("2. Eliminar producto por ID")
    print("3. Actualizar cantidad o precio por ID")
    print("4. Buscar producto(s) por nombre")
    print("5. Mostrar todos los productos")
    print("6. Salir")


def main():
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("👉 Elige una opción (1-6): ")

        # 1) Agregar
        if opcion == "1":
            print("\n🟢 AÑADIR PRODUCTO")
            id_producto = pedir_entero("ID del producto: ")

            if inventario.id_existe(id_producto):
                print("❌ Ya existe un producto con ese ID.")
                continue

            nombre = input("Nombre del producto: ")
            cantidad = pedir_entero("Cantidad: ")
            precio = pedir_float("Precio: ")

            producto = Producto(id_producto, nombre, cantidad, precio)
            inventario.agregar_producto(producto)
            print("✅ Producto agregado correctamente.")

        # 2) Eliminar
        elif opcion == "2":
            print("\n🔴 ELIMINAR PRODUCTO")
            id_producto = pedir_entero("ID del producto a eliminar: ")

            if inventario.eliminar_producto(id_producto):
                print("✅ Producto eliminado correctamente.")
            else:
                print("❌ No se encontró un producto con ese ID.")

        # 3) Actualizar
        elif opcion == "3":
            print("\n🟡 ACTUALIZAR PRODUCTO")
            id_producto = pedir_entero("ID del producto a actualizar: ")

            if not inventario.id_existe(id_producto):
                print("❌ No existe un producto con ese ID.")
                continue

            print("¿Qué deseas actualizar?")
            print("1. Cantidad")
            print("2. Precio")
            print("3. Cantidad y Precio")

            sub_op = input("👉 Elige una opción (1-3): ")

            if sub_op == "1":
                nueva_cantidad = pedir_entero("Nueva cantidad: ")
                inventario.actualizar_producto(id_producto, nueva_cantidad=nueva_cantidad)
                print("✅ Cantidad actualizada.")

            elif sub_op == "2":
                nuevo_precio = pedir_float("Nuevo precio: ")
                inventario.actualizar_producto(id_producto, nuevo_precio=nuevo_precio)
                print("✅ Precio actualizado.")

            elif sub_op == "3":
                nueva_cantidad = pedir_entero("Nueva cantidad: ")
                nuevo_precio = pedir_float("Nuevo precio: ")
                inventario.actualizar_producto(id_producto, nueva_cantidad=nueva_cantidad, nuevo_precio=nuevo_precio)
                print("✅ Cantidad y precio actualizados.")

            else:
                print("❌ Opción inválida.")

        # 4) Buscar por nombre
        elif opcion == "4":
            print("\n🔎 BUSCAR PRODUCTO POR NOMBRE")
            texto = input("Ingresa nombre o parte del nombre: ")

            resultados = inventario.buscar_por_nombre(texto)

            if len(resultados) == 0:
                print("❌ No se encontraron productos.")
            else:
                print(f"✅ Se encontraron {len(resultados)} producto(s):")
                for p in resultados:
                    print("  -", p)

        # 5) Mostrar todos
        elif opcion == "5":
            print("\n📋 LISTA DE PRODUCTOS")
            productos = inventario.mostrar_todos()

            if len(productos) == 0:
                print("⚠️ El inventario está vacío.")
            else:
                for p in productos:
                    print("  -", p)

        # 6) Salir
        elif opcion == "6":
            print("\n👋 Saliendo del sistema... ¡Hasta luego!")
            break

        else:
            print("❌ Opción inválida. Elige un número del 1 al 6.")


if __name__ == "__main__":
    main()

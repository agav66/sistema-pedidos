from models.producto import Producto
from models.cliente import Cliente
from models.pedido import Pedido


def ejecutar_prueba():
    # 1. Crear productos en inventario
    p1 = Producto(1, "Martillo Élite de Seguridad", 25000.0, 10)
    p2 = Producto(2, "Juego de Señales Reflectivas", 45000.0, 5)

    # 2. Crear cliente
    cliente = Cliente(101, "Distribuidora El Norte", "compras@elnorte.com", "3001234567")

    print("=== INVENTARIO INICIAL ===")
    print(p1)
    print(p2)
    print()

    # 3. Crear pedido y agregar productos
    pedido = Pedido(1, cliente)
    pedido.agregar_producto(p1, 3)
    pedido.agregar_producto(p2, 2)

    print("=== RESUMEN DEL PEDIDO ===")
    print(pedido)
    print()

    print("=== INVENTARIO ACTUALIZADO ===")
    print(p1)
    print(p2)
    print()

    # 4. Probar validación de stock insuficiente
    print("=== PRUEBA DE VALIDACIÓN DE STOCK ===")
    try:
        pedido.agregar_producto(p2, 10)
    except ValueError as error:
        print(f"Controlado correctamente: {error}")


if __name__ == "__main__":
    ejecutar_prueba()
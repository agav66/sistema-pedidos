from models.producto import Producto
from models.cliente import Cliente
from models.pedido import Pedido
from services.repositorio_json import RepositorioJSON


def ejecutar_prueba():
    repo = RepositorioJSON()

    # 1. Crear productos y cliente
    p1 = Producto(1, "Martillo Élite de Seguridad", 25000.0, 10)
    p2 = Producto(2, "Juego de Señales Reflectivas", 45000.0, 5)
    cliente = Cliente(101, "Distribuidora El Norte", "compras@elnorte.com", "3001234567")

    # 2. Crear pedido
    pedido = Pedido(1, cliente)
    pedido.agregar_producto(p1, 3)
    pedido.agregar_producto(p2, 2)

    # 3. Guardar estado en JSON
    repo.guardar_estado([p1, p2], [cliente], [pedido])
    print("Estado guardado en data/sistema_pedidos.json")

    # 4. Leer productos desde JSON para confirmar persistencia
    productos_cargados = repo.cargar_productos()
    print("=== PRODUCTOS CARGADOS DESDE JSON ===")
    for prod in productos_cargados:
        print(prod)


if __name__ == "__main__":
    ejecutar_prueba()
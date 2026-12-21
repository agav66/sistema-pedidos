from models.producto import Producto
from models.producto import Producto
from models.cliente import Cliente
from models.pedido import Pedido
from services.repositorio_json import RepositorioJSON


def ejecutar_prueba():
    repo = RepositorioJSON()

    # 1. Intentar restaurar estado previo desde JSON
    productos = repo.cargar_productos()
    clientes = repo.cargar_clientes()
    pedidos = repo.cargar_pedidos(clientes, productos)

    if productos and clientes and pedidos:
        print("=== ESTADO RESTAURADO DESDE JSON ===")
        for c in clientes:
            print(c)
        for p in productos:
            print(p)
        for ped in pedidos:
            print(ped)
        return

    # 2. Si aún no hay datos, crear escenario inicial y guardarlo
    p1 = Producto(1, "Martillo Élite de Seguridad", 25000.0, 10)
    p2 = Producto(2, "Juego de Señales Reflectivas", 45000.0, 5)
    cliente = Cliente(101, "Distribuidora El Norte", "compras@elnorte.com", "3001234567")

    pedido = Pedido(1, cliente)
    pedido.agregar_producto(p1, 3)
    pedido.agregar_producto(p2, 2)

    repo.guardar_estado([p1, p2], [cliente], [pedido])
    print("Estado inicial guardado en data/sistema_pedidos.json")


if __name__ == "__main__":
    ejecutar_prueba()
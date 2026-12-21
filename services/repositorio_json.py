import json
from pathlib import Path
from models.producto import Producto
from models.cliente import Cliente
from models.pedido import Pedido


class RepositorioJSON:
    def __init__(self, ruta_archivo: str = "data/sistema_pedidos.json"):
        self.ruta = Path(ruta_archivo)
        self.ruta.parent.mkdir(parents=True, exist_ok=True)

    def guardar_estado(
        self,
        productos: list[Producto],
        clientes: list[Cliente],
        pedidos: list[Pedido],
    ):
        datos = {
            "productos": [
                {
                    "id_producto": p.id_producto,
                    "nombre": p.nombre,
                    "precio": p.precio,
                    "stock": p.stock,
                }
                for p in productos
            ],
            "clientes": [
                {
                    "id_cliente": c.id_cliente,
                    "nombre": c.nombre,
                    "correo": c.correo,
                    "telefono": c.telefono,
                }
                for c in clientes
            ],
            "pedidos": [
                {
                    "id_pedido": ped.id_pedido,
                    "cliente_id": ped.cliente.id_cliente,
                    "estado": ped.estado,
                    "total": ped.total,
                    "detalles": [
                        {
                            "producto_id": d.producto.id_producto,
                            "nombre": d.producto.nombre,
                            "cantidad": d.cantidad,
                            "precio_unitario": d.precio_unitario,
                            "subtotal": d.subtotal,
                        }
                        for d in ped.detalles
                    ],
                }
                for ped in pedidos
            ],
        }
        with self.ruta.open("w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=2, ensure_ascii=False)

    def cargar_productos(self) -> list[Producto]:
        if not self.ruta.exists():
            return []
        with self.ruta.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        return [
            Producto(
                item["id_producto"],
                item["nombre"],
                item["precio"],
                item["stock"],
            )
            for item in datos.get("productos", [])
        ]
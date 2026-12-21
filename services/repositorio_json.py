import json
from pathlib import Path
from models.producto import Producto
from models.cliente import Cliente
from models.pedido import Pedido, DetallePedido


class RepositorioJSON:
    def __init__(self, ruta_archivo: str = "data/sistema_pedidos.json"):
        self.ruta = Path(ruta_archivo)
        self.ruta.parent.mkdir(parents=True, exist_ok=True)

    def _leer_datos(self) -> dict:
        if not self.ruta.exists():
            return {}
        with self.ruta.open("r", encoding="utf-8") as archivo:
            return json.load(archivo)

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
        datos = self._leer_datos()
        return [
            Producto(
                item["id_producto"],
                item["nombre"],
                item["precio"],
                item["stock"],
            )
            for item in datos.get("productos", [])
        ]

    def cargar_clientes(self) -> list[Cliente]:
        datos = self._leer_datos()
        return [
            Cliente(
                item["id_cliente"],
                item["nombre"],
                item["correo"],
                item.get("telefono", ""),
            )
            for item in datos.get("clientes", [])
        ]

    def cargar_pedidos(
        self,
        clientes: list[Cliente],
        productos: list[Producto],
    ) -> list[Pedido]:
        datos = self._leer_datos()
        clientes_por_id = {c.id_cliente: c for c in clientes}
        productos_por_id = {p.id_producto: p for p in productos}

        pedidos_cargados: list[Pedido] = []
        for item in datos.get("pedidos", []):
            cliente = clientes_por_id.get(item["cliente_id"])
            if cliente is None:
                continue

            pedido = Pedido(item["id_pedido"], cliente)
            pedido.estado = item.get("estado", "PENDIENTE")

            for det in item.get("detalles", []):
                producto = productos_por_id.get(det["producto_id"])
                if producto is None:
                    producto = Producto(
                        det["producto_id"],
                        det.get("nombre", "Producto restaurado"),
                        det.get("precio_unitario", 0.0),
                        0,
                    )
                detalle = DetallePedido(producto, det["cantidad"])
                detalle.precio_unitario = det.get("precio_unitario", producto.precio)
                pedido.detalles.append(detalle)

            pedidos_cargados.append(pedido)

        return pedidos_cargados
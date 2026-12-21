from datetime import datetime
from models.cliente import Cliente
from models.producto import Producto


class DetallePedido:
    def __init__(self, producto: Producto, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        self.producto = producto
        self.cantidad = cantidad
        self.precio_unitario = producto.precio

    @property
    def subtotal(self) -> float:
        return self.precio_unitario * self.cantidad

    def __str__(self) -> str:
        return f"- {self.producto.nombre} x{self.cantidad} (${self.precio_unitario:,.2f} c/u) = ${self.subtotal:,.2f}"


class Pedido:
    def __init__(self, id_pedido: int, cliente: Cliente):
        self.id_pedido = id_pedido
        self.cliente = cliente
        self.fecha = datetime.now()
        self.detalles: list[DetallePedido] = []
        self.estado = "PENDIENTE"

    def agregar_producto(self, producto: Producto, cantidad: int):
        producto.descontar_stock(cantidad)
        detalle = DetallePedido(producto, cantidad)
        self.detalles.append(detalle)

    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self.detalles)

    def __str__(self) -> str:
        lineas = [
            f"Pedido #{self.id_pedido} | Estado: {self.estado} | Fecha: {self.fecha.strftime('%Y-%m-%d %H:%M')}",
            f"Cliente: {self.cliente.nombre}",
            "Productos:",
        ]
        for detalle in self.detalles:
            lineas.append(f"  {detalle}")
        lineas.append(f"TOTAL: ${self.total:,.2f}")
        return "\n".join(lineas)
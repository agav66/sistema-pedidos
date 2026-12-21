class Producto:
    def __init__(self, id_producto: int, nombre: str, precio: float, stock: int):
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = precio  # Usa el setter para validar
        self.stock = stock    # Usa el setter para validar

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float):
        if valor < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._precio = valor

    @property
    def stock(self) -> int:
        return self._stock

    @stock.setter
    def stock(self, valor: int):
        if valor < 0:
            raise ValueError("El stock no puede ser negativo.")
        self._stock = valor

    def descontar_stock(self, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad a descontar debe ser mayor que cero.")
        if cantidad > self._stock:
            raise ValueError(f"Stock insuficiente para '{self.nombre}'. Disponible: {self._stock}")
        self._stock -= cantidad

    def __str__(self) -> str:
        return f"[{self.id_producto}] {self.nombre} | Precio: ${self._precio:,.2f} | Stock: {self._stock}"
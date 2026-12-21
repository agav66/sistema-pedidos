class Cliente:
    def __init__(self, id_cliente: int, nombre: str, correo: str, telefono: str = ""):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("El nombre del cliente no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str):
        if "@" not in valor or "." not in valor:
            raise ValueError(f"El correo '{valor}' no tiene un formato válido.")
        self._correo = valor.strip().lower()

    def __str__(self) -> str:
        tel = self.telefono if self.telefono else "Sin teléfono"
        return f"[{self.id_cliente}] {self._nombre} | Correo: {self._correo} | Tel: {tel}"
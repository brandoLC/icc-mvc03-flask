class Producto:
    def __init__(self, id=None, nombre="", descripcion="", precio=0.0, stock=0):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.stock = stock

    @staticmethod
    def from_row(row):
        if not row:
            return None
        return Producto(
            id=row.get("id"),
            nombre=row.get("nombre"),
            descripcion=row.get("descripcion"),
            precio=float(row.get("precio") or 0),
            stock=int(row.get("stock") or 0),
        )

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "precio": self.precio,
            "stock": self.stock,
        }

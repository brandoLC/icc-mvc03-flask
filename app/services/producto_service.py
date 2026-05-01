from app.models.producto import Producto
from app.repositories.producto_repository import ProductoRepository


class ProductoService:
    def __init__(self):
        self.repository = ProductoRepository()

    def listar(self):
        return self.repository.find_all()

    def obtener(self, id):
        return self.repository.find_by_id(id)

    def crear(self, data):
        self._validar(data)
        producto = Producto(
            nombre=data["nombre"].strip(),
            descripcion=(data.get("descripcion") or "").strip(),
            precio=float(data["precio"]),
            stock=int(data["stock"]),
        )
        return self.repository.create(producto)

    def actualizar(self, id, data):
        self._validar(data)
        existente = self.repository.find_by_id(id)
        if not existente:
            return None
        existente.nombre = data["nombre"].strip()
        existente.descripcion = (data.get("descripcion") or "").strip()
        existente.precio = float(data["precio"])
        existente.stock = int(data["stock"])
        return self.repository.update(existente)

    def eliminar(self, id):
        return self.repository.delete(id)

    def _validar(self, data):
        if not data.get("nombre") or not str(data["nombre"]).strip():
            raise ValueError("El nombre es obligatorio")
        try:
            precio = float(data.get("precio"))
        except (TypeError, ValueError):
            raise ValueError("El precio debe ser numérico")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        try:
            stock = int(data.get("stock"))
        except (TypeError, ValueError):
            raise ValueError("El stock debe ser un entero")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")

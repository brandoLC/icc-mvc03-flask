from app import mysql
from app.models.producto import Producto


class ProductoRepository:
    def find_all(self):
        cur = mysql.connection.cursor()
        cur.execute("SELECT id, nombre, descripcion, precio, stock FROM productos ORDER BY id DESC")
        rows = cur.fetchall()
        cur.close()
        return [Producto.from_row(r) for r in rows]

    def find_by_id(self, id):
        cur = mysql.connection.cursor()
        cur.execute("SELECT id, nombre, descripcion, precio, stock FROM productos WHERE id = %s", (id,))
        row = cur.fetchone()
        cur.close()
        return Producto.from_row(row)

    def create(self, producto):
        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO productos (nombre, descripcion, precio, stock) VALUES (%s, %s, %s, %s)",
            (producto.nombre, producto.descripcion, producto.precio, producto.stock),
        )
        mysql.connection.commit()
        new_id = cur.lastrowid
        cur.close()
        producto.id = new_id
        return producto

    def update(self, producto):
        cur = mysql.connection.cursor()
        cur.execute(
            "UPDATE productos SET nombre=%s, descripcion=%s, precio=%s, stock=%s WHERE id=%s",
            (producto.nombre, producto.descripcion, producto.precio, producto.stock, producto.id),
        )
        mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0

    def delete(self, id):
        cur = mysql.connection.cursor()
        cur.execute("DELETE FROM productos WHERE id = %s", (id,))
        mysql.connection.commit()
        affected = cur.rowcount
        cur.close()
        return affected > 0

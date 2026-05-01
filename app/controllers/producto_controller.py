from flask import Blueprint, render_template, request, redirect, url_for, flash, abort

from app.services.producto_service import ProductoService

producto_bp = Blueprint("productos", __name__, url_prefix="/productos")
service = ProductoService()


@producto_bp.route("/", methods=["GET"])
def listar():
    productos = service.listar()
    return render_template("productos/index.html", productos=productos)


@producto_bp.route("/nuevo", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        try:
            service.crear(request.form)
            flash("Producto creado correctamente.", "success")
            return redirect(url_for("productos.listar"))
        except ValueError as e:
            flash(str(e), "danger")
            return render_template("productos/form.html", producto=request.form, modo="crear")
    return render_template("productos/form.html", producto=None, modo="crear")


@producto_bp.route("/<int:id>", methods=["GET"])
def ver(id):
    producto = service.obtener(id)
    if not producto:
        abort(404)
    return render_template("productos/ver.html", producto=producto)


@producto_bp.route("/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    producto = service.obtener(id)
    if not producto:
        abort(404)

    if request.method == "POST":
        try:
            service.actualizar(id, request.form)
            flash("Producto actualizado correctamente.", "success")
            return redirect(url_for("productos.listar"))
        except ValueError as e:
            flash(str(e), "danger")
            return render_template("productos/form.html", producto=request.form, modo="editar", id=id)

    return render_template("productos/form.html", producto=producto.to_dict(), modo="editar", id=id)


@producto_bp.route("/<int:id>/eliminar", methods=["POST"])
def eliminar(id):
    if service.eliminar(id):
        flash("Producto eliminado correctamente.", "success")
    else:
        flash("No se pudo eliminar el producto.", "danger")
    return redirect(url_for("productos.listar"))

from flask import Flask
from flask_mysqldb import MySQL

from app.config import Config

mysql = MySQL()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    mysql.init_app(app)

    from app.controllers.producto_controller import producto_bp
    app.register_blueprint(producto_bp)

    @app.route("/")
    def home():
        from flask import redirect, url_for
        return redirect(url_for("productos.listar"))

    return app

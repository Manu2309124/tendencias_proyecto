# app/__init__.py

from flask import Flask
from app.extensions import db, migrate
from app.controllers.PedidoController import pedido_bp

def create_app():
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://tendencias:Tendencias%2A2026%21@212.85.2.90:5433/clase_db"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    # Registrar el Blueprint de pedidos
    app.register_blueprint(pedido_bp, url_prefix='/api')

    return app
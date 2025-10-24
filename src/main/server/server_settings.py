from flask import Flask

from src.main.server.connections import redis_connection_handle, sqlite_connection_handle

from src.main.routes.products_routes import products_routes_bp

redis_connection_handle.connect()
sqlite_connection_handle.connect()

app = Flask(__name__)


app.register_blueprint(products_routes_bp)
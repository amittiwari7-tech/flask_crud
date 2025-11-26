from flask import Flask
from mainproject.delegation.routes import delegate_bp
from .database import init_db
def create_app():
    app = Flask(__name__)
    app.register_blueprint(delegate_bp)
    init_db(app)
    return app
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf import CSRFProtect

from config import Config

# Extensiones declaradas globalmente
db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

def create_app(config_class=Config):
    app = Flask(__name__, template_folder="../templates", static_folder="static")
    app.config.from_object(config_class)

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message = "Debes iniciar sesión para acceder a esta página."
    login_manager.login_message_category = "warning"

    # Importaciones diferidas dentro de la función fábrica para evitar importaciones circulares
    from app.routes.auth import auth_bp
    from app.routes.personal import personal_bp
    from app.routes.nomina import nomina_bp
    from app.routes.egresos import egresos_bp
    from app.routes.ascensos import ascensos_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(personal_bp)
    app.register_blueprint(nomina_bp)
    app.register_blueprint(egresos_bp)
    app.register_blueprint(ascensos_bp)

    return app
from flask import Flask
from .config import Config
from .db import db, migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    from .routes import bp as routes_bp
    app.register_blueprint(routes_bp)

    @app.get("/")
    def health():
        return {"status": "ok"}

    return app
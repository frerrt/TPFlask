"""Point d'entrée : l'application factory (la majeure partie est fournie)."""
from flask import Flask, jsonify, render_template, request

import db
from config import Config


def create_app(config=None):
    """Construit et configure l'application Flask."""
    app = Flask(__name__)
    app.config.from_object(Config)
    if config:
        app.config.update(config)

    db.init_app(app)

    from api import bp as api_bp
    from pages import bp as pages_bp
    app.register_blueprint(pages_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    enregistrer_erreurs(app)
    return app


def enregistrer_erreurs(app):
    """Gestionnaires d'erreurs : JSON pour /api, page HTML pour le reste."""

    def pour_api():
        return request.path.startswith("/api")

    # TODO 7a : Gestionnaires 404 et 405 : JSON {"erreur": ..., "code": ...} si request.path commence par /api (utilisez pour_api()), sinon render_template("404.html") avec le bon code.
    pass

    # TODO 7b : Gestionnaire 500 : écrivez le détail dans les logs (app.logger.error(..., exc_info=e.original_exception)) et renvoyez une réponse GÉNÉRIQUE : jamais la trace Python au client.
    pass

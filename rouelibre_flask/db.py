"""Accès à la base : une session SQLAlchemy par requête HTTP (fourni)."""
from flask import current_app, g
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker


def init_app(app):
    """Crée le moteur à partir de app.config['DATABASE_URL'] et nettoie après chaque requête."""
    moteur = create_engine(app.config["DATABASE_URL"])

    @event.listens_for(moteur, "connect")
    def activer_cles_etrangeres(connexion, _):
        connexion.execute("PRAGMA foreign_keys = ON")

    app.extensions["session_factory"] = sessionmaker(moteur, expire_on_commit=False)

    @app.teardown_appcontext
    def fermer_session(_exc):
        session = g.pop("session", None)
        if session is not None:
            session.close()


def get_session():
    """Renvoie la session de la requête en cours (créée à la demande)."""
    if "session" not in g:
        g.session = current_app.extensions["session_factory"]()
    return g.session

"""Configuration de l'application, lue dans les variables d'environnement."""
import os


class Config:
    # En production, SECRET_KEY est définie dans l'environnement, jamais dans le code.
    SECRET_KEY = os.environ.get("SECRET_KEY", "cle-de-developpement-seulement")
    DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///rouelibre.db")

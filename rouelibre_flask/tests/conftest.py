"""Fixtures partagées : une application de test sur une copie de la base (fourni)."""
import shutil

import pytest

from app import create_app
from init_db import creer_base


@pytest.fixture(scope="session")
def base_modele(tmp_path_factory):
    chemin = tmp_path_factory.mktemp("db") / "modele.db"
    creer_base(f"sqlite:///{chemin}")
    return chemin


@pytest.fixture
def app(base_modele, tmp_path):
    copie = tmp_path / "test.db"
    shutil.copy(base_modele, copie)               # chaque test travaille sur sa propre copie
    return create_app({"TESTING": True, "DATABASE_URL": f"sqlite:///{copie}", "SECRET_KEY": "test"})


@pytest.fixture
def client(app):
    return app.test_client()


VALIDE = {"station_depart": 1, "station_arrivee": 2, "type_velo": "électrique", "duree_min": 14}

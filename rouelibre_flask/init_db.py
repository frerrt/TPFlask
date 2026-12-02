"""Crée la base rouelibre.db et la remplit avec les CSV du dossier data/ (fourni).

Usage : python init_db.py
"""
import csv
from pathlib import Path

from sqlalchemy import create_engine, insert
from sqlalchemy.orm import Session

from config import Config
from modeles import Base, Station, Trajet

DATA = Path(__file__).parent / "data"


def lire(nom):
    with open(DATA / nom, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def creer_base(url):
    moteur = create_engine(url)
    Base.metadata.drop_all(moteur)
    Base.metadata.create_all(moteur)
    with Session(moteur) as session:
        session.execute(insert(Station), [
            {"id": int(r["id"]), "nom": r["nom"], "arrondissement": int(r["arrondissement"]),
             "capacite": int(r["capacite"])} for r in lire("stations.csv")])
        session.execute(insert(Trajet), [
            {"id": int(r["id"]), "station_depart": int(r["station_depart"]),
             "station_arrivee": int(r["station_arrivee"]), "type_velo": r["type_velo"],
             "duree_min": int(r["duree_min"]), "debut": r["debut"]} for r in lire("trajets.csv")])
        session.commit()
    moteur.dispose()


if __name__ == "__main__":
    creer_base(Config.DATABASE_URL)
    print("Base prête : 20 stations, 3000 trajets")

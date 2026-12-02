"""Étape 2 : lire des ressources (JSON)."""


def test_e2_liste_stations(client):
    r = client.get("/api/stations")
    assert r.status_code == 200
    assert len(r.json) == 20
    assert {"id", "nom", "arrondissement", "capacite"} <= set(r.json[0])


def test_e2_filtre_arrondissement(client):
    noms = {s["nom"] for s in client.get("/api/stations?arrondissement=11").json}
    assert noms == {"Bastille", "Oberkampf"}


def test_e2_detail_station(client):
    r = client.get("/api/stations/4")
    assert r.status_code == 200
    assert r.json["nom"] == "Châtelet"
    assert r.json["nb_departs"] == 236
    assert r.json["nb_arrivees"] == 231


def test_e2_station_inconnue_404_json(client):
    r = client.get("/api/stations/999")
    assert r.status_code == 404
    assert r.is_json and "erreur" in r.json


def test_e2_converter_int(client):
    assert client.get("/api/stations/abc").status_code == 404

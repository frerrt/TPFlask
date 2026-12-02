"""Étape 5 : créer un trajet via l'API (POST, validation, 201/400/422)."""
from conftest import VALIDE


def test_e5_creation_ok(client):
    r = client.post("/api/trajets", json=VALIDE)
    assert r.status_code == 201
    assert r.json["id"] == 3001
    assert r.headers["Location"].endswith("/api/trajets/3001")
    assert client.get("/api/trajets/3001").status_code == 200        # bien enregistré (commit !)
    assert client.get("/api/trajets").json["total"] == 3001


def test_e5_toutes_les_erreurs_d_un_coup(client):
    r = client.post("/api/trajets", json={"station_depart": 99, "station_arrivee": 99,
                                          "type_velo": "trottinette", "duree_min": -3})
    assert r.status_code == 422
    assert len(r.json["details"]) >= 3


def test_e5_regles_metier(client):
    assert client.post("/api/trajets", json={**VALIDE, "station_arrivee": 1}).status_code == 422
    assert client.post("/api/trajets", json={**VALIDE, "duree_min": 0}).status_code == 422
    assert client.post("/api/trajets", json={**VALIDE, "duree_min": "beaucoup"}).status_code == 422
    assert client.post("/api/trajets", json={**VALIDE, "debut": "hier"}).status_code == 422
    assert client.get("/api/trajets").json["total"] == 3000          # rien n'a été enregistré


def test_e5_corps_illisible_400(client):
    r = client.post("/api/trajets", data="pas du json", content_type="application/json")
    assert r.status_code == 400
    r = client.post("/api/trajets", data="{}", content_type="text/plain")
    assert r.status_code == 400
    r = client.post("/api/trajets", data='{"station_depart": 1}')
    assert r.status_code == 400

    r = client.post("/api/trajets", json=[])
    assert r.status_code == 422
    assert r.json["erreur"] == "Données invalides"
    assert r.json["details"]

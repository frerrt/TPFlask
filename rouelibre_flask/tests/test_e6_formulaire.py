"""Étape 6 : formulaire HTML (GET / POST / redirection / flash)."""
from conftest import VALIDE


def test_e6_affiche_formulaire(client):
    r = client.get("/trajets/nouveau")
    assert r.status_code == 200
    assert "<form" in r.text and 'method="post"' in r.text
    assert "Gare du Nord" in r.text                      # la liste des stations est dans les <select>


def test_e6_post_valide_redirige_et_flash(client):
    r = client.post("/trajets/nouveau", data=VALIDE)
    assert r.status_code == 302
    assert r.headers["Location"].endswith("/trajets")
    suite = client.get(r.headers["Location"])
    assert "Trajet n°3001 créé" in suite.text            # le message flash s'affiche une fois
    assert "Trajet n°3001 créé" not in client.get("/trajets").text


def test_e6_post_invalide_reaffiche(client):
    r = client.post("/trajets/nouveau", data={**VALIDE, "duree_min": "-3", "station_arrivee": "1"})
    assert r.status_code == 422
    assert "<form" in r.text
    assert "n'a pas été enregistré" in r.text
    assert client.get("/api/trajets").json["total"] == 3000


def test_e6_champ_datetime_local(client):
    r = client.post("/trajets/nouveau", data={**VALIDE, "debut": "2026-12-02T09:30"})
    assert r.status_code == 302
    assert client.get("/api/trajets/3001").json["debut"] == "2026-12-02 09:30:00"

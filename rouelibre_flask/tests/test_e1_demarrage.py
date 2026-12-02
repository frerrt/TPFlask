"""Étape 1 : première appli."""


def test_e1_sante(client):
    r = client.get("/api/sante")
    assert r.status_code == 200
    assert r.is_json
    assert r.json["statut"] == "ok"
    assert len(r.json["heure"]) == 19                 # AAAA-MM-JJ HH:MM:SS


def test_e1_accueil(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "RoueLibre" in r.text

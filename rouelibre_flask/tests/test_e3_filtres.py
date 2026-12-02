"""Étape 3 : filtres et pagination."""


def test_e3_defaut(client):
    r = client.get("/api/trajets")
    assert r.status_code == 200
    assert r.json["total"] == 3000
    assert r.json["limit"] == 20 and r.json["offset"] == 0
    assert len(r.json["resultats"]) == 20


def test_e3_type_velo_et_limit(client):
    r = client.get("/api/trajets", query_string={"type_velo": "électrique", "limit": 3})
    assert r.status_code == 200
    assert r.json["total"] == 1197
    assert len(r.json["resultats"]) == 3
    assert all(t["type_velo"] == "électrique" for t in r.json["resultats"])


def test_e3_offset(client):
    r = client.get("/api/trajets?limit=2&offset=10")
    assert [t["id"] for t in r.json["resultats"]] == [11, 12]


def test_e3_parametres_invalides_400(client):
    for url in ("/api/trajets?limit=abc", "/api/trajets?limit=0", "/api/trajets?limit=1000",
                "/api/trajets?offset=-1", "/api/trajets?type_velo=trottinette"):
        r = client.get(url)
        assert r.status_code == 400, url
        assert "erreur" in r.json, url


def test_e3_detail_trajet(client):
    r = client.get("/api/trajets/2")
    assert r.status_code == 200
    assert (r.json["depart"], r.json["arrivee"]) == ("Gare du Nord", "Nation")
    assert client.get("/api/trajets/99999").status_code == 404

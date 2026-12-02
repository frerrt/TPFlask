"""Étape 8 : statistiques et tableau de bord."""


def test_e8_stats_par_type(client):
    r = client.get("/api/stats/par-type")
    assert r.status_code == 200
    par = {x["type_velo"]: x for x in r.json}
    assert par["mécanique"]["nb"] == 1803 and par["mécanique"]["duree_moyenne"] == 19.5
    assert par["électrique"]["nb"] == 1197 and par["électrique"]["duree_moyenne"] == 14.8


def test_e8_stats_par_heure(client):
    par = {x["heure"]: x["nb"] for x in client.get("/api/stats/par-heure").json}
    assert par[18] == 322 and par[8] == 317
    assert sum(par.values()) == 3000


def test_e8_top_stations(client):
    r = client.get("/api/stats/top-stations?n=3")
    assert len(r.json) == 3
    assert r.json[0] == {"nom": "Gare du Nord", "nb_departs": 265}


def test_e8_page_tableau_de_bord(client):
    r = client.get("/tableau-de-bord")
    assert r.status_code == 200
    assert r.text.count("<canvas") == 3
    assert "graph-heure" in r.text and "graph-stations" in r.text
    assert "/api/stats/par-heure" in r.text and "/api/stats/top-stations" in r.text


def test_e8_chartjs_servi_en_local(client):
    assert client.get("/static/chart.umd.js").status_code == 200

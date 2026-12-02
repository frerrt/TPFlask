"""Étape 4 : pages HTML avec Jinja."""


def test_e4_base_navigation(client):
    html = client.get("/").text
    assert "<nav" in html
    assert "/static/style.css" in html
    assert "20 stations" in html and "3000 trajets" in html


def test_e4_liste_stations(client):
    r = client.get("/stations")
    assert r.status_code == 200
    assert "Châtelet" in r.text and "Gare du Nord" in r.text


def test_e4_filtre_stations(client):
    html = client.get("/stations?arrondissement=11").text
    assert "Bastille" in html and "Oberkampf" in html
    assert "Châtelet" not in html


def test_e4_detail_station(client):
    r = client.get("/stations/4")
    assert r.status_code == 200
    assert "Châtelet" in r.text and "236" in r.text and "231" in r.text


def test_e4_station_inconnue_404_html(client):
    r = client.get("/stations/999")
    assert r.status_code == 404
    assert "text/html" in r.content_type


def test_e4_liste_trajets_pagination(client):
    page1 = client.get("/trajets").text
    assert "Page 1 / 150" in page1
    assert "Page 2 / 150" in client.get("/trajets?page=2").text
    assert "Page 1 / 150" in client.get("/trajets?page=abc").text      # valeur invalide : page 1
    assert "Page 150 / 150" in client.get("/trajets?page=9999").text   # trop grand : dernière page


def test_e4_filtre_type_velo(client):
    assert "Page 1 / 60" in client.get("/trajets?type_velo=électrique").text   # 1197 / 20

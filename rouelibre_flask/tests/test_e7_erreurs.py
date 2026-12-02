"""Étape 7 : erreurs propres, journaux et documentation."""


def test_e7_404_json_sur_api(client):
    r = client.get("/api/nimporte-quoi")
    assert r.status_code == 404
    assert r.is_json and r.json["code"] == 404


def test_e7_404_html_hors_api(client):
    r = client.get("/nimporte-quoi")
    assert r.status_code == 404
    assert "text/html" in r.content_type
    assert "Page introuvable" in r.text


def test_e7_405_json(client):
    r = client.delete("/api/stations")
    assert r.status_code == 405
    assert r.is_json and "erreur" in r.json


def test_e7_500_sans_trace(app, caplog):
    app.config.update(TESTING=False, PROPAGATE_EXCEPTIONS=False)

    @app.get("/api/plantage")
    def plantage():
        return 1 / 0

    r = app.test_client().get("/api/plantage")
    assert r.status_code == 500
    assert r.is_json and r.json["code"] == 500
    assert "Traceback" not in r.text and "ZeroDivisionError" not in r.text   # rien de sensible côté client
    assert "ZeroDivisionError" in caplog.text                                # mais tout est dans les logs


def test_e7_documentation_automatique(client):
    r = client.get("/api")
    assert r.status_code == 200
    par_url = {(x["url"]): x for x in r.json}
    assert "/api/stations" in par_url
    assert "GET" in par_url["/api/stations"]["methodes"]
    assert par_url["/api/stations"]["description"].startswith("Liste des stations")
    assert "POST" in par_url["/api/trajets"]["methodes"] or any(
        x["url"] == "/api/trajets" and "POST" in x["methodes"] for x in r.json)


def test_e7_configuration(app):
    assert app.config["SECRET_KEY"]
    assert app.config["DATABASE_URL"].startswith("sqlite:///")

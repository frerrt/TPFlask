"""L'API JSON de RoueLibre (Blueprint monté sur /api)."""
from datetime import datetime

from flask import Blueprint, current_app, jsonify, request, url_for
from sqlalchemy import Integer, cast, func, select

from db import get_session
from modeles import Station, Trajet
from outils import TYPES_VELO, erreur
from validation import valider_trajet

bp = Blueprint("api", __name__)


@bp.get("/sante")
def sante():
    """Vérifie que l'API répond."""
    # TODO 1a : Retournez un dictionnaire {"statut": "ok", "heure": <date et heure du moment>} (datetime.now().strftime). Flask le transforme en JSON.
    return {"statut": "ok", "heure": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),}


@bp.get("/stations")
def liste_stations():
    """Liste des stations (filtre facultatif : ?arrondissement=11)."""
    session = get_session()
    arrondissement = request.args.get("arrondissement", type=int)

    requete = select(Station).order_by(Station.id)
    if arrondissement is not None:
        requete = requete.where(Station.arrondissement == arrondissement)

    stations = session.scalars(requete).all()
    return jsonify([s.en_dict() for s in stations])

@bp.get("/stations/<int:id>")
def detail_station(id):
    """Détail d'une station, avec son nombre de départs et d'arrivées."""
    session = get_session()
    station = session.get(Station, id)
    if station is None:
        return erreur(404, "Station introuvable")

    nb_departs = session.scalar(
        select(func.count()).select_from(Trajet).where(Trajet.station_depart == id)
    )
    nb_arrivees = session.scalar(
        select(func.count()).select_from(Trajet).where(Trajet.station_arrivee == id)
    )

    return jsonify({
        **station.en_dict(),
        "nb_departs": nb_departs,
        "nb_arrivees": nb_arrivees,
    })

@bp.get("/trajets")
def liste_trajets():
    """Liste paginée des trajets (filtre : type_velo ; pagination : limit de 1 à 100, offset)."""
    # TODO 3a : Lisez limit (défaut 20, de 1 à 100), offset (>= 0) et type_velo (mécanique ou électrique). Paramètre invalide : return erreur(400, ...). Sinon jsonify(total=..., limit=..., offset=..., resultats=[...]). Le total tient compte du filtre.
    return erreur(501, "TODO 3a : à écrire")


@bp.get("/trajets/<int:id>")
def detail_trajet(id):
    """Détail d'un trajet."""
    # TODO 3b : Un trajet par son numéro, avec erreur(404, ...) s'il n'existe pas.
    return erreur(501, "TODO 3b : à écrire")


@bp.post("/trajets")
def creer_trajet():
    """Crée un trajet (corps JSON : station_depart, station_arrivee, type_velo, duree_min, debut facultatif)."""
    # TODO 5a : request.get_json(silent=True) ; None : erreur(400, ...). Validez avec valider_trajet ; erreurs : erreur(422, "Données invalides", details=erreurs). Sinon créez le Trajet, session.commit(), puis réponse 201 avec l'en-tête Location (url_for).
    return erreur(501, "TODO 5a : à écrire")


@bp.get("/stats/par-type")
def stats_par_type():
    """Nombre de trajets et durée moyenne par type de vélo."""
    # TODO 8a : Une requête SQLAlchemy avec group_by(Trajet.type_velo) : type_velo, nombre de trajets, durée moyenne arrondie à 1 décimale. Format : [{"type_velo", "nb", "duree_moyenne"}].
    return erreur(501, "TODO 8a : à écrire")


@bp.get("/stats/par-heure")
def stats_par_heure():
    """Nombre de trajets par heure de départ."""
    # TODO 8b : Nombre de trajets par heure de départ : cast(func.strftime("%H", Trajet.debut), Integer), group_by puis order_by. Format : [{"heure", "nb"}].
    return erreur(501, "TODO 8b : à écrire")


@bp.get("/stats/top-stations")
def stats_top_stations():
    """Les stations les plus utilisées au départ (?n=5)."""
    # TODO 8c : Les n stations les plus utilisées au départ (n vient de ?n=5, type=int) : join entre Station et Trajet, group_by, order_by(...desc()), limit(n). Format : [{"nom", "nb_departs"}].
    return erreur(501, "TODO 8c : à écrire")


@bp.get("")
def documentation():
    """Liste des routes de l'API, construite automatiquement à partir des docstrings."""
    # TODO 7c : Parcourez current_app.url_map.iter_rules() : pour chaque règle qui commence par /api, retournez son url, ses methodes (sans HEAD ni OPTIONS) et la 1re ligne de la docstring de sa fonction (current_app.view_functions[regle.endpoint].__doc__).
    return erreur(501, "TODO 7c : à écrire")

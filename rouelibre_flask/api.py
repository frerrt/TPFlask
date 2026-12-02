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
    try:
        offset = int(request.args.get("offset", 0))
        limit = int(request.args.get("limit", 20))
    except (TypeError, ValueError):
        return erreur(400, "limit et offset doivent être des entiers")

    type_velo = request.args.get("type_velo")
    if limit < 1 or limit > 100:
        return erreur(400, "limite doit être entre 1 et 100")
    if offset < 0:
        return erreur(400, "offset doit être >= 0")
    if type_velo is not None and type_velo not in TYPES_VELO:
        return erreur(400, "type_velo doit être mécanique ou électrique")

    session = get_session()
    requete = select(Trajet)
    if type_velo is not None:
        requete = requete.where(Trajet.type_velo == type_velo)
    total = session.scalar(select(func.count()).select_from(requete.subquery()))
    requete = requete.order_by(Trajet.id).limit(limit).offset(offset)
    trajets = session.scalars(requete).all()
    return jsonify(total=total, limit=limit, offset=offset, resultats=[t.en_dict() for t in trajets])


@bp.get("/trajets/<int:id>")
def detail_trajet(id):
    """Détail d'un trajet."""
    session = get_session()
    trajet = session.get(Trajet, id)
    if trajet is None:
        return erreur(404, "Trajet introuvable")

    return jsonify(trajet.en_dict())


@bp.post("/trajets")
def creer_trajet():
    """Crée un trajet (corps JSON : station_depart, station_arrivee, type_velo, duree_min, debut facultatif)."""
    donnees = request.get_json(silent=True)
    if donnees is None:
        return erreur(400, "Corps JSON illisible")

    session = get_session()
    valeurs, erreurs = valider_trajet(donnees, session)
    if erreurs:
        return erreur(422, "Données invalides", details=erreurs)

    trajet = Trajet(**valeurs)
    session.add(trajet)
    session.commit()
    return jsonify(trajet.en_dict()), 201, {
        "Location": url_for("api.detail_trajet", id=trajet.id)
    }


@bp.get("/stats/par-type")
def stats_par_type():
    """Nombre de trajets et durée moyenne par type de vélo."""
    session = get_session()
    requete = (
        select(Trajet.type_velo, func.count(Trajet.id),
               func.round(func.avg(Trajet.duree_min), 1))
        .group_by(Trajet.type_velo)
        .order_by(Trajet.type_velo)
    )
    lignes = session.execute(requete).all()
    return jsonify([
        {"type_velo": type_velo, "nb": nb, "duree_moyenne": float(duree)}
        for type_velo, nb, duree in lignes
    ])


@bp.get("/stats/par-heure")
def stats_par_heure():
    """Nombre de trajets par heure de départ."""
    session = get_session()
    heure = cast(func.strftime("%H", Trajet.debut), Integer)
    requete = (
        select(heure, func.count(Trajet.id))
        .group_by(heure)
        .order_by(heure)
    )
    lignes = session.execute(requete).all()
    return jsonify([{"heure": h, "nb": nb} for h, nb in lignes])


@bp.get("/stats/top-stations")
def stats_top_stations():
    """Les stations les plus utilisées au départ (?n=5)."""
    n = request.args.get("n", 5, type=int)
    if n is None or n < 1:
        n = 5
    session = get_session()
    requete = (
        select(Station.nom, func.count(Trajet.id).label("nb_departs"))
        .join(Trajet, Trajet.station_depart == Station.id)
        .group_by(Station.id, Station.nom)
        .order_by(func.count(Trajet.id).desc(), Station.nom)
        .limit(n)
    )
    lignes = session.execute(requete).all()
    return jsonify([{"nom": nom, "nb_departs": nb} for nom, nb in lignes])


@bp.get("")
def documentation():
    """Liste des routes de l'API, construite automatiquement à partir des docstrings."""
    routes = {}
    for regle in current_app.url_map.iter_rules():
        if not regle.rule.startswith("/api"):
            continue
        methodes = sorted(regle.methods - {"HEAD", "OPTIONS"})
        vue = current_app.view_functions[regle.endpoint]
        doc = (vue.__doc__ or "").strip().splitlines()
        description = doc[0] if doc else ""
        if regle.rule not in routes:
            routes[regle.rule] = {
                "url": regle.rule,
                "methodes": [],
                "description": description,
            }
        routes[regle.rule]["methodes"] = sorted(
            set(routes[regle.rule]["methodes"]) | set(methodes)
        )
    return jsonify(list(routes.values()))

"""Les pages HTML de RoueLibre (Blueprint à la racine)."""
from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from sqlalchemy import func, select

from db import get_session
from modeles import Station, Trajet
from outils import TYPES_VELO
from validation import valider_trajet

bp = Blueprint("pages", __name__)

PAR_PAGE = 20


@bp.get("/")
def accueil():
    """Page d'accueil."""
    # TODO 1b : Pour l'instant, retournez simplement du HTML avec le mot RoueLibre dans un <h1>. À l'étape 4, vous passerez à render_template("accueil.html", nb_stations=..., nb_trajets=...).
    return "TODO 1b : à écrire", 501


@bp.get("/stations")
def liste_stations():
    """Liste des stations, filtrable par arrondissement."""
    # TODO 4a : Lisez ?arrondissement (type=int), filtrez si besoin, triez par nom, puis render_template("stations.html", stations=..., arrondissements=..., choisi=...). La liste des arrondissements : select(Station.arrondissement).distinct().
    return "TODO 4a : à écrire", 501


@bp.get("/stations/<int:id>")
def detail_station(id):
    """Détail d'une station."""
    # TODO 4b : session.get ; None : abort(404). Calculez departs, arrivees et les 10 derniers départs (derniers), puis render_template("station.html", station=..., departs=..., arrivees=..., derniers=...).
    return "TODO 4b : à écrire", 501


@bp.get("/trajets")
def liste_trajets():
    """Liste paginée des trajets (20 par page, du plus récent au plus ancien)."""
    # TODO 4c : Page courante : request.args.get("page", 1, type=int) (jamais en dessous de 1, jamais au-dessus de la dernière). 20 trajets par page, du plus récent au plus ancien, filtre facultatif type_velo. render_template("trajets.html", trajets=..., page=..., nb_pages=..., total=..., type_velo=..., types=TYPES_VELO).
    return "TODO 4c : à écrire", 501


@bp.route("/trajets/nouveau", methods=["GET", "POST"])
def nouveau_trajet():
    """Formulaire de création d'un trajet."""
    # TODO 6a : GET : afficher trajet_form.html (stations, types, erreurs=[], saisie={}). POST : valider_trajet(request.form.to_dict(), session). Erreurs : réafficher le formulaire avec le code 422. Succès : créer, commit, flash(...), puis redirect(url_for("pages.liste_trajets")).
    return "TODO 6a : à écrire", 501


@bp.get("/tableau-de-bord")
def tableau_de_bord():
    """Tableau de bord (graphiques Chart.js alimentés par l'API)."""
    return render_template("tableau_de_bord.html")

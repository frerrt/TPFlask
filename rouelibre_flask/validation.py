"""Validation des données d'un trajet, partagée par l'API (JSON) et le formulaire (HTML)."""
from datetime import datetime

from modeles import Station
from outils import TYPES_VELO


def _entier(valeur):
    """Convertit en int si possible (accepte "12" venant d'un formulaire), sinon None."""
    if isinstance(valeur, bool):
        return None
    if isinstance(valeur, int):
        return valeur
    if isinstance(valeur, str):
        try:
            return int(valeur.strip())
        except ValueError:
            return None
    return None


def _normaliser_date(texte):
    """Accepte "2026-12-02 09:30:00" et "2026-12-02T09:30" (champ datetime-local)."""
    texte = texte.strip().replace("T", " ")
    if len(texte) == 16:
        texte += ":00"
    datetime.strptime(texte, "%Y-%m-%d %H:%M:%S")      # lève ValueError si le format est faux
    return texte


def valider_trajet(donnees, session):
    """Valide un trajet. Renvoie (valeurs, erreurs) : on rapporte TOUTES les erreurs d'un coup."""
    erreurs = []
    if donnees is None:
        donnees = {}
    elif not isinstance(donnees, dict):
        return {}, ["Les données doivent être un objet JSON"]

    depart = _entier(donnees.get("station_depart"))
    arrivee = _entier(donnees.get("station_arrivee"))
    duree = _entier(donnees.get("duree_min"))
    type_velo = donnees.get("type_velo")

    if depart is None:
        erreurs.append("Station de départ invalide")
    elif session.get(Station, depart) is None:
        erreurs.append("Station de départ inconnue")

    if arrivee is None:
        erreurs.append("Station d'arrivée invalide")
    elif session.get(Station, arrivee) is None:
        erreurs.append("Station d'arrivée inconnue")

    if depart is not None and arrivee is not None and depart == arrivee:
        erreurs.append("Les stations de départ et d'arrivée doivent être différentes")

    if type_velo not in TYPES_VELO:
        erreurs.append("Type de vélo invalide")

    if duree is None or duree < 1 or duree > 240:
        erreurs.append("Durée invalide")

    debut = donnees.get("debut")
    debut_normalise = None
    if debut in (None, ""):
        debut_normalise = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    else:
        try:
            debut_normalise = _normaliser_date(str(debut))
        except (TypeError, ValueError):
            erreurs.append("Date de début invalide")

    valeurs = {
        "station_depart": depart,
        "station_arrivee": arrivee,
        "type_velo": type_velo,
        "duree_min": duree,
        "debut": debut_normalise,
    }
    return valeurs, erreurs

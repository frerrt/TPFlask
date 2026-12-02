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
    # TODO 5b : Ecrivez la validation : stations existantes et différentes, type_velo dans TYPES_VELO, duree_min entre 1 et 240, debut facultatif au format AAAA-MM-JJ HH:MM:SS. Rapportez TOUTES les erreurs d'un coup. Renvoyez (valeurs, erreurs). Les fonctions _entier et _normaliser_date sont déjà écrites.
    return {}, ["TODO 5b : à écrire"]

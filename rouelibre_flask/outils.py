"""Petits outils partagés (fournis)."""
from flask import jsonify

TYPES_VELO = ("mécanique", "électrique")


def erreur(code, message, **extra):
    """Réponse d'erreur JSON homogène : {"erreur": ..., "code": ...}."""
    corps = {"erreur": message, "code": code}
    corps.update(extra)
    return jsonify(corps), code

"""Projet 0, partie 2 : simulation de lancers de pièce.

On lance une pièce n fois et on compte les piles et les faces dans un dictionnaire.
"""
import random as rd


def lancer_piece(n):
    """Renvoie un dictionnaire {"pile": ..., "face": ...} après n lancers."""
    resultat = {}
    for i in range(1, n + 1):
        tirage = rd.choice(["pile", "face"])
        if tirage in resultat:
            resultat[tirage] = resultat[tirage] + 1
        else:
            resultat[tirage] = 1
    return resultat


if __name__ == "__main__":
    print(lancer_piece(100))

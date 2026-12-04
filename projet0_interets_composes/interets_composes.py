"""Projet 0 : intérêts composés.

Partie 1 : capital après n années avec un taux annuel fixe.
(La partie 2, la simulation de lancers de pièce, sera ajoutée ensuite.)
"""


def capital_final(capital, taux, annees):
    """Renvoie le capital après `annees` années, intérêts réinvestis chaque année."""
    for i in range(annees):
        capital = capital + taux * capital
    return capital


def capital_par_annees(capital, taux, annees):
    """Renvoie un dictionnaire {année: capital à la fin de cette année}."""
    resultats = {}
    for annee in range(1, annees + 1):
        resultats[annee] = capital_final(capital, taux, annee)
    return resultats


if __name__ == "__main__":
    print(capital_final(1000, 0.05, 10))
    print(capital_par_annees(1000, 0.05, 10))

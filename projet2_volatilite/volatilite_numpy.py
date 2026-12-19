"""Volatilité historique avec numpy, sans boucle.

Même calcul que volatilite.py, en version numpy :
rendements, volatilité journalière et annualisée, jours de baisse,
valeur d'un placement, puis simulation d'une année de rendements.
"""
import numpy as np

prix = np.array([100, 102, 101, 104, 99, 101])

# Rendements journaliers : chaque prix divisé par celui de la veille, moins 1
P1 = prix[1:]
P0 = prix[:-1]
rendements = P1 / P0 - 1

# Volatilité : écart-type en divisant par n - 1 (ddof=1), puis annualisée
vol_jour = np.std(rendements, ddof=1)
vol_annuelle = vol_jour * np.sqrt(252)
print(vol_jour)
print(vol_annuelle)

# Jours de baisse (masque) : nombre et baisse moyenne
baisses = rendements[rendements < 0]
print(baisses)
print(len(baisses))
print(np.mean(baisses))

# Valeur de 100 € investis, jour après jour
print(np.cumprod(rendements + 1) * 100)

# Simulation d'une année de bourse (252 jours) avec la même volatilité
simul_252 = np.random.normal(0, vol_jour, 252)
vol_jour2 = np.std(simul_252, ddof=1)
vol_annuelle2 = vol_jour2 * np.sqrt(252)
print(vol_annuelle2)
tableau = np.cumprod(simul_252 + 1)
print(tableau[-1] * 100)

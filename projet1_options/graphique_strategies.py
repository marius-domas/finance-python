"""Projet 1 : graphique du profit à l'échéance des 4 stratégies sur options.

- Bull call spread : perte max 5 (S_T <= 100), gain max 5 (S_T >= 110), point mort 105.
- Bear put spread : gain max 6 (S_T <= 100), perte max 4 (S_T >= 110), point mort 106.
- Strangle : perte max 6 entre 90 et 110, points morts 84 et 116.
- Butterfly : perte max 3 hors de 90-110, gain max 7 en S_T = 100, points morts 93 et 107.

Les fonctions de profit prennent un seul prix : on les applique prix par prix
avec une liste en compréhension.
"""

import matplotlib.pyplot as plt

from profits_options import (
    profit_bear_spread,
    profit_bull_spread,
    profit_butterfly,
    profit_strangle,
)

prix = list(range(60, 141, 5))  # prix à l'échéance S_T de 60 à 140

gains_bull_spread = [profit_bull_spread(s) for s in prix]
gains_bear_spread = [profit_bear_spread(s) for s in prix]
gains_strangle = [profit_strangle(s) for s in prix]
gains_butterfly = [profit_butterfly(s) for s in prix]

plt.plot(prix, gains_bull_spread, label="Acheteur de bull spread")
plt.plot(prix, gains_bear_spread, label="Acheteur de bear spread")
plt.plot(prix, gains_strangle, label="Acheteur de strangle", linestyle="--")
plt.plot(prix, gains_butterfly, label="Acheteur de butterfly", linestyle="--")
plt.axhline(0, color="black")  # axe des profits = 0
plt.xlabel("Prix à l'échéance S_T")
plt.ylabel("Profit")
plt.legend()
plt.savefig("strategies.png")  # image affichée dans le README
plt.show()

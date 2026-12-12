"""Projet 1 : graphique du profit à l'échéance des 4 positions sur options.

Strike K = 100 et prime = 10 pour le call comme pour le put.
Points morts : 110 pour le call (K + prime), 90 pour le put (K - prime).
Le vendeur gagne l'opposé de l'acheteur : on obtient ses courbes avec oppose().
Straddle = call + put : perte max 20 en S_T = 100, points morts 80 et 120.
"""

import matplotlib.pyplot as plt

from profits_options import profits_call, profits_put, oppose, somme

K = 100
prime = 10
prix = list(range(60, 141, 5))  # prix à l'échéance S_T de 60 à 140

gains_call = profits_call(prix, K, prime)
gains_put = profits_put(prix, K, prime)
gains_vendeur_call = oppose(gains_call)
gains_vendeur_put = oppose(gains_put)
gains_straddle = somme(gains_call, gains_put)  # call + put de même strike

plt.plot(prix, gains_call, label="Acheteur de call")
plt.plot(prix, gains_put, label="Acheteur de put")
plt.plot(prix, gains_vendeur_call, label="Vendeur de call", linestyle="--")
plt.plot(prix, gains_vendeur_put, label="Vendeur de put", linestyle="--")
plt.plot(prix, gains_straddle, label="Straddle", linewidth=3)
plt.axhline(0, color="black")  # axe des profits = 0
plt.xlabel("Prix à l'échéance S_T")
plt.ylabel("Profit")
plt.legend()
plt.savefig("profits_positions.png")  # image affichée dans le README
plt.show()

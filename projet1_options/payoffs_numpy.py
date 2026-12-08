"""Projet 1 (version numpy) : profit à l'échéance du straddle, sans boucle.

np.maximum travaille sur tout le tableau d'un coup (contrairement à max).
Le straddle est la somme du profit du call et du profit du put : les tableaux
numpy s'additionnent position par position avec un simple +.
Points morts du straddle : K - (2 primes) et K + (2 primes), soit 80 et 120.
"""

import matplotlib.pyplot as plt
import numpy as np

K = 100
prime = 10

prix = np.arange(60, 141, 5)  # prix à l'échéance S_T de 60 à 140

gains_call = np.maximum(prix - K, 0) - prime
gains_put = np.maximum(K - prix, 0) - prime
gains_straddle = gains_call + gains_put

plt.plot(prix, gains_straddle, label="Straddle", linewidth=3)
plt.axhline(0, color="black")  # axe des profits = 0
plt.xlabel("Prix à l'échéance S_T")
plt.ylabel("Profit")
plt.legend()
plt.show()

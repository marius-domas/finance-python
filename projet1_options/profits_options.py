"""Projet 1 : profit d'une option à l'échéance.

Le profit d'une option, c'est son payoff moins la prime payée pour l'acheter.
- call : payoff = max(S - K, 0)
- put  : payoff = max(K - S, 0)
avec S le prix du sous-jacent à l'échéance et K le prix d'exercice (strike).

Le fichier graphique_payoffs.py trace le profit des 4 positions (acheteur et vendeur de call et de put).
Straddle = call + put de même strike (somme des deux profits).
Étape suivante : numpy à la place des boucles, puis les spreads.
"""


def profit_call(S, K, prime):
    payoff = max(S - K, 0)
    gain = payoff - prime
    return gain


def profit_put(S, K, prime):
    payoff = max(K - S, 0)
    gain = payoff - prime
    return gain


def profits_call(prix, K, prime):
    gain = []
    for i in prix:
        gain.append(profit_call(i, K, prime))
    return gain


def profits_put(prix, K, prime):
    gain = []
    for i in prix:
        gain.append(profit_put(i, K, prime))
    return gain


def oppose(gains):
    """Profit du vendeur : l'opposé de celui de l'acheteur, à chaque prix."""
    gains_opposes = []
    for i in gains:
        gains_opposes.append(-i)
    return gains_opposes


def somme(gain1, gain2):
    """Somme de deux listes de gains, position par position (utile pour le straddle)."""
    total = []
    for i in range(len(gain1)):
        total.append(gain1[i] + gain2[i])
    return total


if __name__ == "__main__":
    print(profit_call(120, 100, 10))   # 10
    print(profit_call(90, 100, 10))    # -10
    print(profit_put(80, 100, 5))      # 15
    print(profit_put(110, 100, 5))     # -5
    print(profits_call([80, 90, 100, 110, 120, 130], 100, 10))  # [-10, -10, -10, 0, 10, 20]
    print(profits_put([80, 90, 100, 110, 120, 130], 100, 10))   # [10, 0, -10, -10, -10, -10]
    print(oppose([10, 0, -10]))                                  # [-10, 0, 10]
    print(somme([1, 2, 3], [10, 20, 30]))                        # [11, 22, 33]

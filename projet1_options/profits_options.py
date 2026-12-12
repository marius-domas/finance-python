"""Projet 1 : profit d'une option à l'échéance.

Le profit d'une option, c'est son payoff moins la prime payée pour l'acheter.
- call : payoff = max(S - K, 0)
- put  : payoff = max(K - S, 0)
avec S le prix du sous-jacent à l'échéance et K le prix d'exercice (strike).

Le fichier graphique_profits_positions.py trace le profit des 4 positions (acheteur et vendeur de call et de put).
Straddle = call + put de même strike (somme des deux profits).
Bull call spread = call acheté (strike 100) + call vendu (strike 110) : perte max 5, gain max 5.
Strangle = put acheté (strike 90) + call acheté (strike 110) : perte max 6 entre 90 et 110.
Bear put spread = put acheté (strike 110) + put vendu (strike 100) : perte max 4, gain max 6.
Butterfly = call acheté (strike 90) + 2 calls vendus (strike 100) + call acheté (strike 110) : perte max 3, gain max 7 à S = 100.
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


def profit_bull_spread(S):
    """Call acheté (K = 100, prime 10) moins le profit d'un call de K = 110 (prime 5), qu'on vend."""
    gain = profit_call(S, 100, 10) - profit_call(S, 110, 5)
    return gain


def profit_strangle(S):
    """Put acheté (K = 90, prime 3) et call acheté (K = 110, prime 3)."""
    gain = profit_call(S, 110, 3) + profit_put(S, 90, 3)
    return gain


def profit_bear_spread(S):
    """Put acheté (K = 110, prime 8) moins le profit d'un put de K = 100 (prime 4), qu'on vend."""
    gain = profit_put(S, 110, 8) - profit_put(S, 100, 4)
    return gain


def profit_butterfly(S):
    """Call acheté (K = 90, prime 14), 2 calls vendus (K = 100, prime 7), call acheté (K = 110, prime 3)."""
    gain = profit_call(S, 90, 14) - 2*profit_call(S, 100, 7) + profit_call(S, 110, 3)
    return gain


if __name__ == "__main__":
    print(profit_call(120, 100, 10))   # 10
    print(profit_call(90, 100, 10))    # -10
    print(profit_put(80, 100, 5))      # 15
    print(profit_put(110, 100, 5))     # -5
    print(profits_call([80, 90, 100, 110, 120, 130], 100, 10))  # [-10, -10, -10, 0, 10, 20]
    print(profits_put([80, 90, 100, 110, 120, 130], 100, 10))   # [10, 0, -10, -10, -10, -10]
    print(oppose([10, 0, -10]))                                  # [-10, 0, 10]
    print(somme([1, 2, 3], [10, 20, 30]))                        # [11, 22, 33]
    print(profit_bull_spread(90))    # -5
    print(profit_bull_spread(105))   # 0
    print(profit_bull_spread(130))   # 5
    print(profit_strangle(80))       # 4
    print(profit_strangle(100))      # -6
    print(profit_strangle(120))      # 4
    print(profit_bear_spread(90))    # 6
    print(profit_bear_spread(105))   # 1
    print(profit_bear_spread(120))   # -4
    print(profit_butterfly(85))      # -3
    print(profit_butterfly(100))     # 7
    print(profit_butterfly(105))     # 2
    print(profit_butterfly(120))     # -3

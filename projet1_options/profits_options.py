"""Projet 1 : profit d'une option à l'échéance.

Le profit d'une option, c'est son payoff moins la prime payée pour l'acheter.
- call : payoff = max(S - K, 0)
- put  : payoff = max(K - S, 0)
avec S le prix du sous-jacent à l'échéance et K le prix d'exercice (strike).

Étape suivante : tracer ces profits avec numpy et matplotlib (call, put, straddle).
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


if __name__ == "__main__":
    print(profit_call(120, 100, 10))   # 10
    print(profit_call(90, 100, 10))    # -10
    print(profit_put(80, 100, 5))      # 15
    print(profit_put(110, 100, 5))     # -5
    print(profits_call([80, 90, 100, 110, 120, 130], 100, 10))  # [-10, -10, -10, 0, 10, 20]

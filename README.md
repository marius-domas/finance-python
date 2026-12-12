# finance-python

Projets Python autour de la finance de marché : intérêts composés, payoffs, Black-Scholes.

Je suis étudiant en pré-master à l'EDHEC et j'apprends Python pas à pas en vue d'un stage en finance de marché. Ce dépôt rassemble mes projets, du plus simple au plus avancé.

## Contenu

| Dossier | Contenu | État |
|---|---|---|
| `projet0_interets_composes/` | Intérêts composés et simulation de lancers de pièce | Terminé |
| `projet1_options/` | Profit d'un call et d'un put à l'échéance, graphique des 4 positions (acheteur et vendeur), stratégies (straddle, spreads, strangle, butterfly) et leur graphique | Terminé |
| `leetcode/` | Exercices LeetCode résolus (1, 9, 217, 242, 412, 1295, 1470, 1480, 1512, 1929) | En cours |

## Projet 1 : profit à l'échéance des 4 stratégies

![Profit des 4 stratégies](projet1_options/strategies.png)

Bull call spread (100/110), bear put spread (110/100), strangle (90/110) et butterfly (90/100/110). Code : `projet1_options/graphique_strategies.py`.

## Projets prévus

1. Graphiques des payoffs d'options (call, put, straddle) avec numpy et matplotlib
2. Rendements et volatilité d'actions avec Yahoo Finance et pandas
3. Bêta d'une action contre son indice
4. Pricer Black-Scholes, puis Monte Carlo

## Lancer un projet

```bash
python projet0_interets_composes/interets_composes.py
cd projet1_options && python graphique_strategies.py
```

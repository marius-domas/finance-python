# finance-python

Projets Python autour de la finance de marché : intérêts composés, options (profits et stratégies), Black-Scholes.

Je suis étudiant en pré-master à l'EDHEC et j'apprends Python pas à pas en vue d'un stage en finance de marché. Ce dépôt rassemble mes projets, du plus simple au plus avancé.

## Contenu

| Dossier | Contenu | État |
|---|---|---|
| `projet0_interets_composes/` | Intérêts composés et simulation de lancers de pièce | Terminé |
| `projet1_options/` | `profits_options.py` : profit d'un call et d'un put à l'échéance, puis des stratégies (straddle, bull et bear spread, strangle, butterfly). `graphique_profits_positions.py` : profit des 4 positions (acheteur et vendeur) et du straddle. `profit_straddle_numpy.py` : straddle avec numpy. `graphique_strategies.py` : profit des 4 stratégies | Terminé |
| `leetcode/` | Exercices LeetCode résolus (1, 9, 217, 242, 412, 1295, 1470, 1480, 1512, 1929) | En cours |

## Projet 1 : profit à l'échéance des 4 stratégies

![Profit des 4 stratégies](projet1_options/strategies.png)

Bull call spread (100/110), bear put spread (110/100), strangle (90/110) et butterfly (90/100/110). Code : `projet1_options/graphique_strategies.py`.

## Projets prévus

- Projet 2 : rendements et volatilité d'actions avec Yahoo Finance et pandas
- Projet 3 : bêta d'une action contre son indice
- Projet 4 : pricer Black-Scholes, puis Monte Carlo

## Lancer un projet

```bash
python projet0_interets_composes/interets_composes.py
cd projet1_options && python graphique_strategies.py
```

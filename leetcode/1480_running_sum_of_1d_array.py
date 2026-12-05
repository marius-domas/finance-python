"""LeetCode 1480 : Running Sum of 1d Array
(https://leetcode.com/problems/running-sum-of-1d-array/).

Idée : on garde une somme qui grandit à chaque élément et on l'ajoute
à la liste résultat à chaque tour.
"""


class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        somme = 0
        resultat = []
        for i in nums:
            somme = somme + i
            resultat.append(somme)
        return resultat

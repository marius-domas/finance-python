"""LeetCode 1470 : Shuffle the Array (https://leetcode.com/problems/shuffle-the-array/).

Idée : la liste est [x1..xn, y1..yn] ; à chaque indice k on ajoute nums[k]
puis nums[k + n] pour obtenir [x1, y1, x2, y2, ...].
"""


class Solution:
    def shuffle(self, nums: list[int], n: int) -> list[int]:
        resultat = []
        for k in range(n):
            resultat.append(nums[k])
            resultat.append(nums[k + n])
        return resultat

"""LeetCode 1 : Two Sum (https://leetcode.com/problems/two-sum/).

Idée : on teste toutes les paires (i, j) avec deux boucles et on renvoie
les indices dont la somme vaut target.
Amélioration possible : un dictionnaire des nombres déjà vus (une seule boucle).
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

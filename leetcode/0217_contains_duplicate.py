"""LeetCode 217 : Contains Duplicate (https://leetcode.com/problems/contains-duplicate/).

Idée : on parcourt la liste en gardant dans un dictionnaire les nombres déjà vus.
Si un nombre est déjà dans le dictionnaire, il y a un doublon.
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        already = {}
        for numero in nums:
            if numero in already:
                return True
            else:
                already[numero] = 1
        return False

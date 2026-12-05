"""LeetCode 1295 : Find Numbers with Even Number of Digits
(https://leetcode.com/problems/find-numbers-with-even-number-of-digits/).

Idée : pour chaque nombre, on compte ses chiffres en divisant par 10 jusqu'à 0,
puis on garde ceux qui ont un nombre pair de chiffres.
"""


class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        for n in nums:
            even = 0
            while n > 0:
                n = n // 10
                even = even + 1
            if even % 2 == 0:
                count = count + 1
        return count

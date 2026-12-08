"""LeetCode 1929 : Concatenation of Array (https://leetcode.com/problems/concatenation-of-array/).

Idée : la liste demandée est nums recopiée deux fois, l'une à la suite de l'autre.
On fait donc deux boucles for successives, avec la même ligne append(nums[i]).
Piège corrigé : append(x) ajoute un seul élément et renvoie None ; ajouter la liste
elle-même créerait une liste imbriquée au lieu de recopier les valeurs.
"""


class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        concatenation = []
        for i in range(len(nums)):
            concatenation.append(nums[i])
        for i in range(len(nums)):
            concatenation.append(nums[i])
        return concatenation


if __name__ == "__main__":
    s = Solution()
    assert s.getConcatenation([1, 2, 1]) == [1, 2, 1, 1, 2, 1]
    assert s.getConcatenation([1, 3, 2, 1]) == [1, 3, 2, 1, 1, 3, 2, 1]
    print("OK")

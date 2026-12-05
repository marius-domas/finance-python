"""LeetCode 242 : Valid Anagram (https://leetcode.com/problems/valid-anagram/).

Idée : on compte les lettres de chaque mot dans un dictionnaire, puis on
compare les deux dictionnaires (l'ordre des clés ne compte pas).
"""


def compter(mot):
    compteur = {}
    for lettre in mot:
        if lettre in compteur:
            compteur[lettre] = compteur[lettre] + 1
        else:
            compteur[lettre] = 1
    return compteur


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return compter(s) == compter(t)

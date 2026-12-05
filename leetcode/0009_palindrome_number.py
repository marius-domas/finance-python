"""LeetCode 9 : Palindrome Number (https://leetcode.com/problems/palindrome-number/).

Idée : on reconstruit le nombre à l'envers chiffre par chiffre (x % 10 donne
le dernier chiffre, x // 10 l'enlève), puis on compare avec l'original.
"""


class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        original = x
        inverse = 0
        while x > 0:
            chiffre = x % 10
            inverse = inverse * 10 + chiffre
            x = x // 10
        return original == inverse

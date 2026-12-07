"""LeetCode 1512 : Number of Good Pairs (https://leetcode.com/problems/number-of-good-pairs/).

Idée : une paire (i, j) est bonne si nums[i] == nums[j] avec i < j.
On parcourt les positions i, puis les positions j situées après i
(range(i + 1, ...)) pour ne compter chaque paire qu'une fois.
"""


class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        total = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    total = total + 1
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.numIdenticalPairs([1, 2, 3, 1, 1, 3]) == 4
    assert s.numIdenticalPairs([1, 1, 1, 1]) == 6
    assert s.numIdenticalPairs([1, 2, 3]) == 0
    print("OK")

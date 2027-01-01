from typing import List


class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        ans = []

        def dfs(start: int, path: List[int]) -> None:
            if len(path) >= 2:
                ans.append(path[:])

            # Track values already tried at this recursion level to prevent duplicate subsequences
            used = set()
            for i in range(start, len(nums)):

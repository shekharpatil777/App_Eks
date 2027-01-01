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
                if nums[i] in used:
                    continue
                if not path or nums[i] >= path[-1]:
                    used.add(nums[i])
                    path.append(nums[i])
                    dfs(i + 1, path)
                    path.pop()

        dfs(0, [])
        return ans
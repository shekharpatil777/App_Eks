import math


class Solution:
    def smallestGoodBase(self, n: str) -> str:
        n = int(n)
        max_m = int(math.log(n, 2))  # Maximum possible exponent m (since k >= 2)

        # Try largest m first because a larger m yields a smaller base k
        for m in range(max_m, 1, -1):
            k = int(n ** (1 / m))
            if k >= 2 and (k ** (m + 1) - 1) // (k - 1) == n:
                return str(k)

        # Fallback: m = 1, where n in base (n - 1) is always "11"
        return str(n - 1)
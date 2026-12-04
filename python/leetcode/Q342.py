class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        # 0x55555555 is a 32-bit mask with bits set at odd positions (1st, 3rd, 5th, ... from right)
        return n > 0 and (n & (n - 1)) == 0 and (n & 0x55555555) != 0
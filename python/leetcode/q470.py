# The rand7() API is already defined for you.
# def rand7() -> int:
# @return a random integer in the range 1 to 7


class Solution:
    def rand10(self) -> int:
        while True:
            # Generates a uniform integer in [1, 49]
            num = (rand7() - 1) * 7 + rand7()
            # Reject 41..49 so each of 1..10 appears exactly 4 times
            if num <= 40:
                return (num - 1) % 10 + 1
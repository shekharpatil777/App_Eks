from typing import List


class Solution:

  def findContentChildren(self, g: List[int], s: List[int]) -> int:
    # Sort greed factors and cookie sizes in ascending order
    g.sort()
    s.sort()

    child_i = 0
    cookie_j = 0

    # Iterate through both lists until we run out of children or cookies
    while child_i < len(g) and cookie_j < len(s):
      # If the current cookie satisfies the current child
      if s[cookie_j] >= g[child_i]:
        child_i += 1  # Child is content; move to the next child

      # Move to the next cookie whether it was used or was too small
      cookie_j += 1

    return child_i
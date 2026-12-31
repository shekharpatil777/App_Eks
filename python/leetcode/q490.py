from collections import deque
from typing import List

class Solution:
    def hasPath(self, maze: List[List[int]], start: List[int], destination: List[int]) -> bool:
        m, n = len(maze), len(maze[0])
        visited = set([(start[0], start[1])])
        queue = deque([(start[0], start[1])])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        dest = (destination[0], destination[1])

        while queue:
            r, c = queue.popleft()
            if (r, c) == dest:
                return True

            for dr, dc in directions:
                nr, nc = r, c
                # Keep rolling while the next cell is in bounds and open (0)
                while 0 <= nr + dr < m and 0 <= nc + dc < n and maze[nr + dr][nc + dc] == 0:
                    nr += dr
                    nc += dc

                # (nr, nc) is now the stopping position
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc))

        return False
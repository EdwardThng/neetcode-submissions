from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        d = deque([])
        rows, cols = len(grid), len(grid[0])
        count = 0
        visited = set()
        minutes = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    count += 1
                if grid[i][j] == 2:
                    d.append((i, j))
                    visited.add((i, j))

        while d and count > 0:
            for _ in range(len(d)):
                r, c = d.popleft()
                for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                    nr = r + dr
                    nc = c + dc

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1                and (nr, nc) not in visited:
                        d.append((nr, nc))
                        visited.add((nr, nc))
                        count -= 1
            minutes += 1
        
        if count > 0:
            return -1 
        else:
            return minutes
        
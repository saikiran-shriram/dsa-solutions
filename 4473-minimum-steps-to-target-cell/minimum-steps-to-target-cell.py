class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        from collections import deque
        queue = deque()
        visited = set()
        for r in range(len(grid)) :
            for c in range(len(grid[0])) :
                if (r,c) in visited :
                    continue
                if r == 0 and grid[r][c] & 1:
                    queue.append((r, c, 1))
                    visited.add((r,c))
                if r == len(grid)-1 and grid[r][c] & 4:
                    queue.append((r, c, 1))
                    visited.add((r,c))
                if c == 0 and grid[r][c] & 8:
                    queue.append((r, c, 1))
                    visited.add((r,c))
                if c == len(grid[0])-1 and grid[r][c] & 2:
                    queue.append((r, c, 1))
                    visited.add((r,c))
        while queue:
            r,c,steps = queue.popleft()
            if [r,c] == target :
                return steps
            if grid[r][c] & 1: 
                nr, nc = r-1, c
                if nr >= 0 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc, steps+1))
            if grid[r][c] & 2: 
                nr,nc = r,c+1
                if nc <= len(grid[0])-1 and (nr,nc) not in visited :
                    visited.add((nr, nc))
                    queue.append((nr, nc, steps+1))
            if grid[r][c] & 4: 
                nr ,nc = r+1,c
                if nr <= len(grid)-1 and (nr,nc) not in visited :
                    visited.add((nr, nc))
                    queue.append((nr, nc, steps+1))
            if grid[r][c] & 8: 
                nr,nc = r,c-1
                if nc >= 0 and (nr,nc) not in visited :
                    visited.add((nr, nc))
                    queue.append((nr, nc, steps+1))
        return -1


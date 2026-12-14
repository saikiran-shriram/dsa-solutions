import heapq
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        rows = len(heights)
        cols = len(heights[0])
        dist = [[float('inf')  for _ in range(cols) ] for _ in range(rows)]
        effort = 0
        dist[0][0] = 0
        heap = [(0, 0, 0)]
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        while heap :
            effort, r, c = heapq.heappop(heap)
            if r == rows -1 and c == cols - 1 :
                return effort
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    continue
                newEffort = max(effort, abs(heights[r][c] - heights[nr][nc]))
                if newEffort < dist[nr][nc]:
                    dist[nr][nc] = newEffort
                    heapq.heappush(heap, (newEffort, nr, nc))
            
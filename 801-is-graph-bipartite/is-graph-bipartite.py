class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        from collections import deque
        color = {}
        for v in range(len(graph)):
            color[v] = -1
        queue = deque()
        for v in range(len(graph)):
            if color[v] == -1:
                color[v] = 0
                queue.append(v)
                while queue :
                    node = queue.popleft()
                    for nei in graph[node] :
                        if color[nei] == -1:
                            queue.append(nei)
                            color[nei] = 1 - color[node]
                        elif color[nei] == color[node] : 
                            return False   
        return True
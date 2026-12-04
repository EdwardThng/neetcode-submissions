from collections import deque
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        adj = [[] for _ in range(n)]
        d = deque([0])

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = {0}
        while d:
            node = d.popleft()
            for nei in adj[node]:
                if nei not in visited:
                    visited.add(nei)
                    d.append(nei)

        return len(visited) == n

class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        min_dist = [float("inf")] * n
        visited = [False] * n
        min_dist[0] = 0

        def dist(a, b):
            return abs(a[0] - b[0]) + abs(a[1] - b[1])
        
        total = 0
        for _ in range(n):
            u = -1
            for x in range(n):
                if not visited[x] and (u == -1 or min_dist[x] < min_dist[u]):
                    u = x
            
            visited[u] = True
            total += min_dist[u]

            for v in range(n):
                if not visited[v]:
                    min_dist[v] = min(min_dist[v], dist(points[u], points[v]))

        return total 

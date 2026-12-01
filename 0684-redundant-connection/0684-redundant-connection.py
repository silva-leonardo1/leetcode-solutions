class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        parent = [i for i in range(len(edges) + 1)]
 
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        for u, v in edges:
            print(u, v)
            rootu, rootv = find(u), find(v)

            if rootu == rootv:
                return [u, v]
            parent[rootu] = rootv
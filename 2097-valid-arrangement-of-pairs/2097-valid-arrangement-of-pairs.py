from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        deg = defaultdict(int)
        graph = defaultdict(list)

        for u, v in pairs:
            graph[u].append(v)
            deg[u] += 1
            deg[v] -= 1
        
        start = pairs[0][0]

        for n, s in deg.items():
            if s == 1:
                start = n
                break
        
        path, stack = [], [start]

        while stack:
            curr = stack[-1]
            if graph[curr]:
                stack.append(graph[curr].pop())
            else:
                path.append(stack.pop())
        
        path.reverse()
        return [[path[i], path[i+1]] for i in range(len(path) - 1)] 
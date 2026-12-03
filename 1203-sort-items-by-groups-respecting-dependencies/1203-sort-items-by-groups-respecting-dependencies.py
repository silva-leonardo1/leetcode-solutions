from collections import deque
class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        groups = [[] for _ in range(m)]
        for i, g in enumerate(group):
            if g == -1:
                group[i] = len(groups)
                groups.append([i])
            else:
                groups[g].append(i)

        graph = [[] for _ in range(n)]
        degree = [0] * n
        groups_degree = [0] * len(groups)

        for i, items in enumerate(beforeItems):
            for item in items:
                graph[item].append(i)
                degree[i] += 1
                if group[item] != group[i]:
                    groups_degree[group[i]] += 1
        group_dq = deque(g for g, d in enumerate(groups_degree) if d == 0)
        ans = []

        while group_dq:
            current_group = group_dq.popleft()
            items_dq = deque(item for item in groups[current_group] if degree[item] == 0)

            while items_dq:
                current_item = items_dq.popleft()
                ans.append(current_item)

                for dependency in graph[current_item]:
                    degree[dependency] -= 1
                    if group[dependency] != current_group:
                        groups_degree[group[dependency]] -= 1
                        if groups_degree[group[dependency]] == 0:
                            group_dq.append(group[dependency])
                    elif degree[dependency] == 0:
                        items_dq.append(dependency)

        return ans if len(ans) == n else []
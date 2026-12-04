from collections import defaultdict
class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        n = len(accounts)
        parent = list(range(n))
        size = [1] * n
        emailid = {}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            return True

        for i in range(n):
            for j in range(1, len(accounts[i])):
                if accounts[i][j] not in emailid:
                    emailid[accounts[i][j]] = i
                else:
                    union(i, emailid[accounts[i][j]])
        
        groups = defaultdict(list)

        for email, accid in emailid.items():
            groups[find(accid)].append(email)
        
        return [[accounts[root][0]] + sorted(emails) for root, emails in groups.items()]
            
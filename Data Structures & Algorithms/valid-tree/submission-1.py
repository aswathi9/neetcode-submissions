class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!=n-1:
            return False
        neighbors={i : [] for i in range(n)}
        for a,b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)
        visited=set()
        def dfs(node):
            visited.add(node)
            for nb in neighbors[node]:
                if nb not in visited:
                    visited.add(nb)
                    dfs(nb)
        dfs(0)
        return len(visited)==n
            
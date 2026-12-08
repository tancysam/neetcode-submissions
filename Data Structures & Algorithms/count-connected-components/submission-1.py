class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        adj = {}

        for u,v in edges:
            adj.setdefault(u, [])
            adj.setdefault(v, [])
            adj[v].append(u)
            adj[u].append(v)

        print(adj)
        
        visited = set()

        def dfs(node):
            if node in visited:
                return
            
            if node in adj:
                for n in adj[node]:
                    visited.add(node)
                    dfs(n)

        components = 0

        for node in range(0,n):

            if node not in visited:
                dfs(node)
                components += 1
        
        return components
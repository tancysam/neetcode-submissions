class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if n == 1:
            return True
            
        adj = {}

        for u, v in edges:
            adj.setdefault(u, [])
            adj[u].append(v)
            adj.setdefault(v, [])
            adj[v].append(u)

        def dfs(root: int,parent, visited: set) -> bool:

            if root in visited:
                return False
            
            visited.add(root)

            if root in adj:
                for neigh in adj[root]:
                    if neigh != parent:
                        if dfs(neigh,root,visited) is False:
                            return False
            else:
                return True

            return True
        
        visited = set()
        search = dfs(0,None,visited)

        return len(visited) == len(adj.keys()) and search
                


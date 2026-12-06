class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #topographical sort

        adj = {}
        topo = []
        
        adj = [[] for _ in range(numCourses)]
        indegrees = [0] * numCourses

        print(adj)
        for v, u in prerequisites:
            adj[u].append(v)
            indegrees[v] += 1
        
        queue = deque()
        for i in range(len(indegrees)):
            if indegrees[i] == 0:
                queue.append(i)

        while queue:
            tmp = queue.popleft()
            topo.append(tmp)
            for e in adj[tmp]:
                indegrees[e] -= 1
                if indegrees[e] == 0:
                    queue.append(e)
        
        if len(topo) < numCourses:
            return []
        else:
            return topo
            


        


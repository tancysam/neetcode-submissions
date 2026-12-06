class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #topographical sort

        adj = {}
        topo = []
        
        adj = [[] for _ in range(numCourses)]
        indegrees = [0] * numCourses

        print(adj)
        for u, v in prerequisites:
            adj[u].append(v)
            indegrees[v] += 1
        
        queue = deque()
        for i in range(len(indegrees)):
            if indegrees[i] == 0:
                queue.append(i)

        while len(queue) > 0:
            for _ in range(len(queue)):
                tmp = queue.popleft()
                topo.append(tmp)
                for e in adj[tmp]:
                    indegrees[e] -= 1
                    if indegrees[e] == 0:
                        queue.append(e)
        
        if len(topo) < numCourses:
            return []
        else:
            return topo[::-1]
            


        


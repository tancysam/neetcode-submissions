class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {}
        
        if numCourses == 0:
            return True

        # Build adj list
        for pre in prerequisites:
            adj.setdefault(pre[1], [])
            adj[pre[1]].append(pre[0])
        

        # construct dfs function
        completed=set()

        def dfs(course, visited):

            if course in visited:
                return False
            if course in completed:
                return True
            
            visited.add(course)

            if course in adj:
                courseList = adj[course]

                for c in courseList:
                    tmp = dfs(c, visited)
                    if tmp is False:
                        return False

            visited.remove(course)
            completed.add(course)
            return True

        #start dfs on courses

        for course in adj.keys():
            if dfs(course, set()) is False:
                return False
        
        return True

        

                
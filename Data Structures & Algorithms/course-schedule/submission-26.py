class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)

        for c1, c2 in prerequisites:
            graph[c1].append(c2)

        visited = set()
        path = set()
        def hasCycle(c):
            
            if c in path:
                return True
            if c in visited:
                return False    
            visited.add(c)
            path.add(c)
            for neigh in graph[c]:
                if hasCycle(neigh):
                    return True
            

            path.remove(c)

            return False

        
        for course in range(numCourses):
            if hasCycle(course):
                return False

        return True
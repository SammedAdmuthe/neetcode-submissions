class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        

        visited = set()
        def hasCycle(node, par):
            visited.add(node)
            for neigh in graph[node]:
                if neigh in visited and neigh != par:
                    return True
                elif neigh != par:
                    if hasCycle(neigh, node):
                        return True
            
            return False

        if hasCycle(0, -1):
            return False


        return len(visited) == n
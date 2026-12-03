class DSU:

    def __init__(self, n):
        self.par = [i for i in range(n)]
    
    def find(self, v):
        while self.par[v] != v:
            v = self.par[v]
            self.par[v] = self.par[self.par[v]]
        return v

    def union(self, u, v):

        par_u = self.find(u)
        par_v = self.find(v)

        if par_u == par_v:
            return False

        self.par[par_u] = par_v
        return True

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = DSU(n)
        res = n
        for u, v in edges:
            if dsu.union(u, v):
                res-=1
        
        return res
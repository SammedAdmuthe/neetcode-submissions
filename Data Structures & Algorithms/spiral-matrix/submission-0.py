class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        

        '''
            (r1, c1)
            (r1, c2)
            (r2, c2)
            (r2, c1)
        '''

        r1, c1 = 0, 0
        r2, c2 = len(matrix)-1, len(matrix[0])-1

        res = []
        while(r1 <= r2 and c1 <= c2):

            for i in range(c1, c2+1):
                res.append(matrix[r1][i])
            r1+=1
            for i in range(r1, r2+1):
                res.append(matrix[i][c2])
            c2-=1

            if r1 > r2 or c1 > c2:
                break
            for i in range(c2, c1-1, -1):
                res.append(matrix[r2][i])
            r2-=1
            for i in range(r2, r1-1, -1):
                res.append(matrix[i][c1])
            c1+=1

        return res
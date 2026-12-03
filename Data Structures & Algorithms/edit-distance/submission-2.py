class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        dp = {}
        def editDistance(i, j):
            
            if i == len(word1) and j == len(word2):
                return 0
            if i == len(word1):
                return len(word2) - j

            if j == len(word2):
                return len(word1) - i  

            if (i, j) in dp:
                return dp[(i, j)]

            if word1[i] == word2[j]:
                return editDistance(i+1, j+1)

            dp[(i, j)] = 1 + min(editDistance(i, j+1), editDistance(i+1, j), editDistance(i+1, j+1))

            return dp[(i, j)]

            

        return editDistance(0, 0)
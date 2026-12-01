class Solution:
    def checkValidString(self, s: str) -> bool:
        '''
            if open < close:
                return false

            if c == "*":
                add open, add close or do nothing
        '''
        dp = {}

        def isValid(i, o, c):

            if o < c:
                return False

            if i == len(s):
                return o == c

            if (i, o, c) in dp:
                return dp[(i, o, c)]
            
            if s[i] == '(':
                dp[(i, o, c)] = isValid(i+1, o+1, c)
                return dp[(i, o, c)]

            if s[i] == ')':
                dp[(i, o, c)] = isValid(i+1, o, c+1)
                return dp[(i, o, c)]

            if s[i] == '*':
                dp[(i, o, c)] = isValid(i+1, o, c+1) or isValid(i+1, o+1, c) or isValid(i+1, o, c)
                return dp[(i, o, c)]

            return False


        return isValid(0, 0, 0)
class Solution:
    def checkValidString(self, s: str) -> bool:
        '''
            if open < close:
                return false

            if c == "*":
                add open, add close or do nothing
        '''
        dp = {}

        def isValid(i, o):

            if o < 0:
                return False

            if i == len(s):
                return o == 0

            if (i, o) in dp:
                return dp[(i, o)]
            
            if s[i] == '(':
                dp[(i, o)] = isValid(i+1, o+1)
                return dp[(i, o)]

            if s[i] == ')':
                dp[(i, o)] = isValid(i+1, o-1)
                return dp[(i, o)]

            if s[i] == '*':
                dp[(i, o)] = isValid(i+1, o-1) or isValid(i+1, o+1) or isValid(i+1, o)
                return dp[(i, o)]

            return False


        return isValid(0, 0)
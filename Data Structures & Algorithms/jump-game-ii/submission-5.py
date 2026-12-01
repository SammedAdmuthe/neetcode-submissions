class Solution:
    def jump(self, nums: List[int]) -> int:
        

        n = len(nums)
        res = 0
        l, r = 0, 0

        while r < n-1:
            jump = 0
            for j in range(l, r+1):
                jump = max(jump, j + nums[j])

            l = r + 1
            r = jump
            res+=1

        return res
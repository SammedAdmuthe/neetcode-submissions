class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        '''

            1, 5
            2, 3
            3, 4
        '''

        intervals.sort()
        end = intervals[0][1]
        res = 0
        for i in range(1, len(intervals)):
            if intervals[i][0]>=end:
                end = intervals[i][1]

            elif intervals[i][1] > end:
                res+=1
            else:
                res+=1
                end = intervals[i][1]

        return res
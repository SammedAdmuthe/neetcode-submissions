class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        l = 0

        latest_indx = defaultdict(int)
        for indx, c in enumerate(s):
            latest_indx[c] = indx
        res = []
        later =  -1
        for r in range(len(s)):
            later = max(later, latest_indx[s[r]])

            if later == r:
                res.append(r - l + 1)
                l = r + 1


        return res

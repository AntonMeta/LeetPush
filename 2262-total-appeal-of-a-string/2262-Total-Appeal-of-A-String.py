class Solution:
    def appealSum(self, s: str) -> int:
        last = {}   
        cur = 0    
        res = 0
        for i, c in enumerate(s):
            cur += i - last.get(c, -1)
            last[c] = i
            res += cur
        return res
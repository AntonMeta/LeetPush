class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        m = len(s)-1
        n = (len(s)+1)//2
        for i in range(n):
            if s[i] == s[m-i]:
                return i
        return -1
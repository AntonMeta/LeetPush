class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)
        for x in range(len(s)):
            if x % 2 == 1:
                continue
            elif x+1 < len(s): 
                s[x+1] = chr(ord(s[x]) + int(s[x+1]))
        return "".join(s)
        
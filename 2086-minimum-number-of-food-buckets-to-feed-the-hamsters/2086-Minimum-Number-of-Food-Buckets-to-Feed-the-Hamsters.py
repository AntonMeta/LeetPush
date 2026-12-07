class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        for i, c in enumerate(s):
            if c == 'H':
                if i and s[i-1] == 'F':
                    continue
                if i + 1 < len(s) and s[i+1] == '.':
                    s[i+1] = 'F'
                elif i and s[i-1] == '.':
                    s[i-1] = 'F'
                else:
                    return -1
        return s.count('F')
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        inf = float('inf')

        L = [inf] * (n + 1)
        L[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            L[i + 1] = j

        R = [-1] * (n + 1)
        R[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            R[i] = j
            j -= 1

        return any(L[i] < R[i + 1] for i in range(n))
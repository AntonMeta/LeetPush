class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        seen = set()

        def dp(i, j, d):
            if (i, j, d) in seen:
                return False
            seen.add((i, j, d))

            if i == n and j == m:
                return d == 0
            if i < n and s1[i].isdigit():
                k = i
                while k < n and s1[k].isdigit():
                    k += 1
                    if dp(k, j, d + int(s1[i:k])): return True
                return False
            if j < m and s2[j].isdigit():
                k = j
                while k < m and s2[k].isdigit():
                    k += 1
                    if dp(i, k, d - int(s2[j:k])): return True
                return False
            if d > 0:
                return j < m and dp(i, j + 1, d - 1)
            if d < 0:
                return i < n and dp(i + 1, j, d + 1)
            return i < n and j < m and s1[i] == s2[j] and dp(i + 1, j + 1, 0)

        return dp(0, 0, 0)
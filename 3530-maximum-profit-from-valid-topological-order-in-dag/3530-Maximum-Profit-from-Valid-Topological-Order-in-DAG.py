class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0 for _ in range(n)]
        for u, v in edges:
            pre[v] |= 1 << u

        dp = {0: 0}

        for pos in range(1, n + 1):
            new = {}
            for mask, val in dp.items():
                for v in range(n):
                    if not mask >> v & 1 and mask & pre[v] == pre[v]:
                        m = mask | 1 << v
                        new[m] = max(new.get(m, 0), val + score[v] * pos)
            dp = new

        return dp[(1 << n) - 1]
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0 for _ in range(n+2)]

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        res = 0
        cur = 0         
        covered = -1  
        for i in range(n):
            cur += diff[i]
            if cur == 0 and i > covered:
                res += 1
                covered = i + 2

        return res
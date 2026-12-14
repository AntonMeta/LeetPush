class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        res = 0
        for rows in (grid, grid[::-1]):
            prev = [0] * len(grid[0])
            for row in rows:
                cur = row[:]
                for j in range(1, len(row) - 1):
                    if row[j]:
                        cur[j] = 1 + min(prev[j-1:j+2])
                        res += cur[j] - 1
                prev = cur
        return res
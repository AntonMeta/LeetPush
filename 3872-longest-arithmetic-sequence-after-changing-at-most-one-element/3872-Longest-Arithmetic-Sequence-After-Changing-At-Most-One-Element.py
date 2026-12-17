class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2: return n
        L, R = [1]*n, [1]*n
        L[1] = R[n-2] = 2
        for i in range(2, n):
            L[i] = L[i-1]+1 if nums[i]-nums[i-1] == nums[i-1]-nums[i-2] else 2
        for i in range(n-3, -1, -1):
            R[i] = R[i+1]+1 if nums[i+1]-nums[i] == nums[i+2]-nums[i+1] else 2
        ans = max(min(n, max(L[i], R[i]) + 1) for i in range(n))
        for i in range(1, n-1):
            s = nums[i+1] - nums[i-1]
            if s % 2 == 0:
                d = s // 2
                a = L[i-1] if i >= 2 and nums[i-1]-nums[i-2] == d else 1
                b = R[i+1] if i+2 < n and nums[i+2]-nums[i+1] == d else 1
                ans = max(ans, a + 1 + b)
        return ans
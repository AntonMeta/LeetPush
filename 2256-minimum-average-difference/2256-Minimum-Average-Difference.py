class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        pairs = {}
        left = 0

        for i in range(n):
            left += nums[i]
            right = total - left
            if i == n - 1:
                pairs[i] = abs(left // (i + 1) - 0)
            else:
                pairs[i] = abs(left // (i + 1) - right // (n - 1 - i))

        return min(pairs, key=pairs.get)
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = [abs(x) for x in nums]
        
        res = 1
        for _ in range(2):
            res*=max(nums)
            nums.remove(max(nums))
        return 100000 * res
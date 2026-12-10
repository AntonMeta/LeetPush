class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        numbers = {}
        for i, x in enumerate(nums):
            numbers[x] = i
        for operation in operations:
            idx = numbers[operation[0]]
            nums[idx] = operation[1]
            numbers[operation[1]] = idx
        return nums
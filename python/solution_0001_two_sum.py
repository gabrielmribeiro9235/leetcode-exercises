class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d = {}

        for i, num in enumerate(nums):
            if num in d:
                return [d.get(num), i]

            d[target - num] = i
        
        return []

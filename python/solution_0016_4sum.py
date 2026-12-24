class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        result = []

        for i in range(len(nums) - 3):
            for j in range(i + 1, len(nums) - 2):
                current_target = target - nums[i] - nums[j]
                left = j + 1
                right = len(nums) - 1
                while left < right:
                    if nums[left] + nums[right] == current_target:
                        if [nums[i], nums[j], nums[left], nums[right]] not in result:
                            result.append([nums[i], nums[j], nums[left], nums[right]])
                        left += 1
                        right -= 1
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
                        while left < right and nums[right] == nums[right + 1]:
                            right -= 1
                    elif nums[left] + nums[right] > current_target:
                        right -= 1
                    else:
                        left += 1
        
        return result

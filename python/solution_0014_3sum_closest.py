class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()

        result = nums[0] + nums[1] + nums[2]

        for i in range(len(nums) - 2):            
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                current = nums[i] + nums[left] + nums[right]

                if current == target:
                    return target

                if abs(current - target) < abs(result - target):
                    result = current

                if current > target:
                    right -= 1
                else:
                    left += 1

        return result

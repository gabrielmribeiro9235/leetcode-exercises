class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        smallest = []
        biggest = []
        total = len(nums1) + len(nums2)
        half = total // 2

        if len(nums1) <= len(nums2):
            smallest = nums1
            biggest = nums2
        else:
            smallest = nums2
            biggest = nums1
        
        left = 0
        right = len(smallest) - 1
        while True:
            middle1 = (left + right) // 2
            middle2 = half - middle1 - 2

            max_left1 = smallest[middle1] if middle1 >= 0 else float("-infinity")
            min_right1 = smallest[middle1 + 1] if middle1 < len(smallest) - 1 else float("infinity")
            max_left2 = biggest[middle2] if middle2 >= 0 else float("-infinity")
            min_right2 = biggest[middle2 + 1] if middle2 < len(biggest) - 1 else float("infinity")

            if max_left1 <= min_right2 and max_left2 <= min_right1:
                if total % 2:
                    return min(min_right1, min_right2)

                return (max(max_left1, max_left2) + min(min_right1, min_right2)) / 2
            elif max_left1 > min_right2:
                right = middle1 - 1
            else:
                left = middle1 + 1

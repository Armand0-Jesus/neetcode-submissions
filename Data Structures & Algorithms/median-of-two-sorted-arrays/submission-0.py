# Median of Two Sorted Arrays
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        total = len(nums1) + len(nums2)
        half = total // 2
        low = 0
        high = len(nums1)

        while low <= high:
            cut1 = (low + high) // 2
            cut2 = half - cut1

            left1 = nums1[cut1 - 1] if cut1 > 0 else float("-inf")
            right1 = nums1[cut1] if cut1 < len(nums1) else float("inf")
            left2 = nums2[cut2 - 1] if cut2 > 0 else float("-inf")
            right2 = nums2[cut2] if cut2 < len(nums2) else float("inf")

            if left1 > right2:
                high = cut1 - 1
            elif left2 > right1:
                low = cut1 + 1
            else:
                largest_left = max(left1, left2)
                smallest_right = min(right1, right2)

                if total % 2 == 1:
                    return smallest_right

                return (largest_left + smallest_right) / 2
        
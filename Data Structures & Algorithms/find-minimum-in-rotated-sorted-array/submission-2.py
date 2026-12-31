class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 1
        right = len(nums) - 1
        minimum = min(nums)
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
                # minimum = nums[right]
            else:
                right = mid
                # minimum = nums[right]
        
        return minimum
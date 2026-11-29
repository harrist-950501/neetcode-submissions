class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        l, r = 0, len(nums) - 1
        while r >= l:
            m = l + (r - l) // 2
            if nums[m] < nums[(m - 1) % len(nums)]:
                return nums[m]
            elif nums[m] >= nums[0] and nums[m] >= nums[-1]:
                l = m + 1
            else:
                r = m - 1
            
        return -1
                
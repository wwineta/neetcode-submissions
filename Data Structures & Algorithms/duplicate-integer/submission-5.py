class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sorted = nums.sort()
        index = 1
        while index < len(nums):
            if nums[index-1] == nums[index]:
                return True
            index += 1
        return False
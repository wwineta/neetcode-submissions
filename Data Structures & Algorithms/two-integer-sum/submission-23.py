class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_to_index = dict()
        for i in range(len(nums)):
            nums_to_index[nums[i]] = i
        for num in nums:
            c = target - num
            if c in nums_to_index and (nums.index(num) != nums_to_index[c]):
                if num == c:
                    return [nums.index(num), nums_to_index[num]]
                return [nums_to_index[num], nums_to_index[c]]
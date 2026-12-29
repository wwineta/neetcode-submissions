class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        read = dict()
        for i, n in enumerate(nums):
            complement = target - n
            if complement in read:
                return [read[complement], i]
            read[n] = i
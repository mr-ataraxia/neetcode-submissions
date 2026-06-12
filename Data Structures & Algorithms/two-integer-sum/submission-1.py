class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dex = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in dex:
                return [dex[diff], i]
            dex[n] = i
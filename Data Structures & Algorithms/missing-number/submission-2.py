class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        ret = 0
        for i in range(len(nums)+1):
            ret^=i
        for num in nums:
            ret^=num
        return ret
            
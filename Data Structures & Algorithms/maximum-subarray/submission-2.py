class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        else:
            cur, best = nums[0], nums[0]
            for i in range(1, len(nums)):
                cur = max(cur + nums[i], nums[i])
                best = max(best, cur)
            return best
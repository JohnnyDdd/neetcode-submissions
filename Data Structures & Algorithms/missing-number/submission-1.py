class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        dic = {i:0 for i in range(len(nums)+1)}
        for num in nums:
            dic[num] = 1
        for num in dic.keys():
            if not dic[num]: return num
            
            
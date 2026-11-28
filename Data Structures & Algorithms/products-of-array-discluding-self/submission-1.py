class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        temp = 1
        res = [1] * l
        for i in range(len(nums)):
            if i == 0:
                 res[i] = temp
                 continue
            temp *= nums[i - 1]
            res[i] = temp
        temp = 1
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                res[i] *= temp
                continue
            temp *= nums[i + 1]
            res[i] *= temp
        
        return res
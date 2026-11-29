class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums) - 2):
            if(i > 0 and nums[i - 1] == nums[i]):
                continue
            if(nums[i] > 0):
                break
            l = i + 1
            r = len(nums) - 1
            t = - nums[i]
            while(l < r):
                k = nums[l] + nums[r]
                if k == t:
                    res.append([nums[i],nums[l],nums[r]])
                    r -= 1
                    l += 1
                    while l < r and nums[l - 1] == nums[l]:
                        l += 1
                    while l < r and nums[r + 1] == nums[r]:
                        r -= 1
                elif k > t:
                    r -= 1
                else:
                    l += 1   
        return res  

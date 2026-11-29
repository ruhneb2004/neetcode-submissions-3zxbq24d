class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = set(nums)
        longest = 0
        
        for i in range(len(nums)):
            tempL = 0
            j = 0
            if((nums[i] - 1) in n):
                continue
            while((nums[i] + j) in n):
                tempL += 1
                j += 1
            longest = max(longest, tempL)
        return longest
class Solution:
    def search(self, nums: List[int], target: int) -> int:

        if nums[0] <= nums[-1]:
            return self.bs(nums, target)
        
        l, r = 0, len(nums) - 1
        
        while l <= r:
            m = l + (r - l) // 2

            if nums[m] == target:
                return m

            if nums[l] <= nums[m]:
                if target > nums[m] or target < nums[l]:
                    l = m + 1
                else:
                    r = m - 1
            else:
                if target < nums[m] or target > nums[r]:
                    r = m - 1
                else:
                    l = m + 1
        return -1



        return -1

    def bs(self, a: List[int], target: int) -> int:
        l, r = 0, len(a) - 1

        while l <= r:
            m = l + (r - l) // 2

            if a[m] == target:
                return m
            elif a[m] > target:
                r = m - 1
            else:
                l = m + 1
        return -1



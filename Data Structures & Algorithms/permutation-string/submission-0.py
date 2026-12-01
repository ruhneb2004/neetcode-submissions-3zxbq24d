class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count = {}
        for i in range(len(s1)):
            count[s1[i]] = count.get(s1[i], 0) + 1
        
        l,r = 0, 0
        temp = count.copy()
        while r < len(s2):
            if(s2[r] in temp and temp[s2[r]] != 0):
                temp[s2[r]] -= 1
                r += 1
                if (r - l) == len(s1):
                    return True
            else:
                l += 1
                r = l
                temp = count.copy()
                c = 0
        return False
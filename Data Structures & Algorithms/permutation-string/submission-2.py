class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        count, window = {}, {}
        for i in range(len(s1)):
            count[s1[i]] = count.get(s1[i], 0) + 1
            window[s2[i]] = window.get(s2[i],0) + 1
        
        l,r = 0, len(s1) - 1
        while r < len(s2):
            if count == window:
                return True
            else:
                window[s2[l]] -= 1
                if window[s2[l]] == 0:
                    del window[s2[l]]
                l += 1
                r += 1
                if r != len(s2):
                    window[s2[r]] = window.get(s2[r],0) + 1
        return False
        
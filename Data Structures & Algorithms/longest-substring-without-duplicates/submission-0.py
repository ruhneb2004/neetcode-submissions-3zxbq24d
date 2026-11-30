class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st = set()
        if len(s) == 0:
            return 0   
        
        m = 1
        l, r = 0, 0
        while(r < len(s)):
            while l < r and s[r] in st:
                st.discard(s[l])
                l += 1
            st.add(s[r])
            m = max(m, len(st))
            r += 1
        return m

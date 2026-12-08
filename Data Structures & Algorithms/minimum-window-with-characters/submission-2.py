class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""
        window, checkWin = {},{}
        resL = float("inf")
        res = [-1,-1]

        for c in t:
            checkWin[c] = checkWin.get(c, 0) + 1
        need, have = len(checkWin), 0

        l, r = 0, 0
        while r < len(s):
            if s[r] in checkWin:
                window[s[r]] = window.get(s[r], 0) + 1
                if window[s[r]] == checkWin[s[r]]:
                    have += 1

            while need == have:
                if resL > r - l + 1:
                    res = [l, r + 1]
                    resL = r - l + 1
                if s[l] in window:
                    window[s[l]] -= 1
                    if window[s[l]] < checkWin[s[l]]:
                        have -= 1
                l += 1
            
            r += 1
        l, r = res
        return s[l:r] if resL != float("inf") else ""
        
            

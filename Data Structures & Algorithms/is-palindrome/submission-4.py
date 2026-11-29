class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not s.strip():
            return True
        s = s.lower()
        st, e = 0, len(s) - 1    
        while (st <= e):
            while(st < e and not (s[st]).isalnum()):
                st += 1
            while(st < e and not (s[e]).isalnum()):
                e -= 1
            if(s[st] != s[e]):
                return False
            st += 1
            e -= 1
        return True
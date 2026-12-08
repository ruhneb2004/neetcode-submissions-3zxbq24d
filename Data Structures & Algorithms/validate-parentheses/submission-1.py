class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        if s[0] == ')' or s[0] == ']' or s[0] == '}':
            return False
        
        for c in s:
            if c == '(' or c == '{' or c == '[':
                st.append(c)
            elif st and ((c == ')' and st[-1] == '(') or (c == '}' and st[-1] == '{') or (c == ']' and st[-1] == '[')):
                st.pop()
            else:
                return False
        isEmpty = not st
        return isEmpty




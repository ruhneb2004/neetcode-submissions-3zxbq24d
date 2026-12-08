class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {
            '+' : lambda x,y: x + y,
            '-' : lambda x,y: x - y,
            '*' : lambda x,y: x * y,
            '/' : lambda x, y: int(x/y)
        }
        s = []
        for t in tokens:
            if t == '+' or t == '-' or t == '*' or t == '/':
                b = int(s.pop())
                a = int(s.pop())
                s.append(str(ops[t](a,b)))
            else:
                s.append(t)
        return int(s.pop())
        
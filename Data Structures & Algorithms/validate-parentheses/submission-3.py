class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        #opn = ['{', '[', '(']
        #cls = [')', ']', '}']

        opn = "{[("
        cls = ")]}"

        hmap = {'{': '}', '[':']', '(':')'}
        for c in s:
            if c in opn:
                stack.append(c)
            else:
                if not stack or c != hmap[stack.pop()]:
                    return False
        
        if len(stack):
            return False
    
        return True
        
class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack = [] # index of open parenthesis
        bad_indices = []

        for i in range(len(s)):
            if s[i] == '(':
                stack.append(i)
            elif s[i] == ')':
                if stack:
                    stack.pop()
                else:
                    bad_indices.append(i)
        
        bad_indices.extend(stack)
        bad_indices = set(bad_indices)
        res = ""
        for i in range(len(s)):
            if i in bad_indices:
                continue
            res += s[i]
        return res
        

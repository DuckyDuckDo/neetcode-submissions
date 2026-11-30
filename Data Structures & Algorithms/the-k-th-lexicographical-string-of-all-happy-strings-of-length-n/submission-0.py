class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        # So we don't need to search all 
        if k > (3 * 2**(n-1)): return ""

        res = []
        def dfs(s, n):
            if len(s) == n:
                res.append(s)
                return
            
            for char in ['a', 'b', 'c']:
                if s and char == s[-1]:
                    continue
                dfs(s + char, n)
        dfs("", n)
        return res[k-1]









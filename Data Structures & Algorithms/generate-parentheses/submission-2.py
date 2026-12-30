class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []


        def generate(s, open, close):
            if len(s) == 2 * n:
                res.append(s)
            
            if open < n:
                generate(s + '(', open + 1, close)

            if close < open:
                generate(s + ')', open, close + 1)


        generate("", 0, 0)
        return res
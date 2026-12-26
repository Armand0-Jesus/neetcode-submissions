# Generate Parentheses
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        res = []

        def dfs(open_paren, closed_paren):
            if open_paren == closed_paren == n:
                res.append("".join(stack))
                return
            
            if open_paren < n:
                stack.append("(")
                dfs(open_paren + 1, closed_paren)
                stack.pop()
            
            if closed_paren < open_paren:
                stack.append(")")
                dfs(open_paren, closed_paren + 1)
                stack.pop()

        dfs(0, 0)
        return res

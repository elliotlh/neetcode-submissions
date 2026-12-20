class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        results: List[str] = []

        def permute(open: int, closed: int, curr: str):
            # I have 2 choices, I can keep opening,
            # or I can close what I have already opened
            if open == 0 and closed == 0:
                results.append(curr)
                return
            if open > 0:
                permute(open - 1, closed, curr + "(")
            if closed > 0 and closed > open:
                permute(open, closed - 1, curr + ")")
        permute(n, n, "")
        return results




        
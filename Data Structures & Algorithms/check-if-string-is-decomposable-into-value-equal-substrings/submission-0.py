class Solution:
    def isValidThree(self, s: str, i: int) -> bool:
        # abcd
        # 0123
        if i >= len(s) - 2:
            return False
        return self.isValidTwo(s, i) and self.isValidTwo(s, i + 1)

    def isValidTwo(self, s: str, i: int) -> bool:
        if i >= len(s) - 1:
            return False
        return s[i] == s[i + 1]

    def isDecomposable(self, s: str) -> bool:
        i = 0
        used_two = False
        while i < len(s):
            if self.isValidThree(s, i):
                i += 3
            elif used_two:
                return False
            elif self.isValidTwo(s, i):
                used_two = True
                i += 2
            else:
                return False
        return used_two
        





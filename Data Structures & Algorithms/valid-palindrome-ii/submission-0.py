class Solution:
    def verifyPalindrome(self, s: str, start: int, end: int) -> (bool, int, int):
        while start <= end:
            if s[start] != s[end]:
                return False, start, end
            start += 1
            end -= 1
        return True, start, end


    def validPalindrome(self, s: str) -> bool:
        used_deletion = False
        valid, start, end = self.verifyPalindrome(s, 0, len(s) - 1)
        if valid:
            return True
        left, _, _ = self.verifyPalindrome(s, start + 1, end)
        right, _, _ = self.verifyPalindrome(s, start, end - 1)
        return left or right

        
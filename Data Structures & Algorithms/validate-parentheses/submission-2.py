class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        expects = {
            ')': '(',
            ']': '[',
            '}': '{',
        }
        for char in s:
            if char not in expects:
                stack.append(char)
                continue
            if not stack or expects[char] != stack.pop():
                return False
        return len(stack) == 0
            
            
                
            
        
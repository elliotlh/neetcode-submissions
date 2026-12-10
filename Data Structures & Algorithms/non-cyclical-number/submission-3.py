class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set([n])
        while n != 1:
            n = sum(list(map(lambda x: int(x) ** 2 , list(str(n)))))
            if n in seen:
                return False
            seen.add(n)

        return True

        
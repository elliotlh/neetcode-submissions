from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache
        def check(i: int) -> int:
            # I can't do anything
            if i >= len(nums):
                return 0
            # I can always do nothing
            choose_to_do_nothing = check(i + 1)
            # Or if I rob, then I disqualify myself from robbing this neighbor
            choose_to_rob = nums[i] + check(i + 2)
            return max(choose_to_do_nothing, choose_to_rob)
        return check(0)
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = set(nums)
        biggest_seq = 0
        for num in nums:
            if (num - 1) not in seq:
                seq_len = 0
                candidate = num
                while candidate in seq:
                    candidate += 1
                    seq_len += 1
                biggest_seq = max(biggest_seq, seq_len)
        return biggest_seq

        
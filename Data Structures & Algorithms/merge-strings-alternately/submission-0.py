class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merged = []
        for i in range(min(len(word1), len(word2))):
            merged.extend([word1[i], word2[i]])
        res = ''.join(merged)
        if len(word1) > len(word2):
            return res + word1[len(res) // 2:]
        elif len(word1) < len(word2):
            return res + word2[len(res) // 2:]
        else:
            return res

        
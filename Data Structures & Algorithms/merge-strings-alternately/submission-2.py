class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merged = []
        k = min(len(word1), len(word2))
        for i in range(k):
            merged.extend([word1[i], word2[i]])
        res = ''.join(merged)
        if len(word1) > len(word2):
            return res + word1[k:]
        elif len(word1) < len(word2):
            return res + word2[k:]
        else:
            return res

        
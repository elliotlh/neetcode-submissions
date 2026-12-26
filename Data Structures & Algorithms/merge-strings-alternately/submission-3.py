class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merged = []
        k = min(len(word1), len(word2))
        for i in range(k):
            merged.extend([word1[i], word2[i]])
        return ''.join(merged) + word1[k:] + word2[k:]
        
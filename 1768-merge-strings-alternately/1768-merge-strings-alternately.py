class Solution:
    def mergeAlternately(self, word1, word2):
        res = ''
        for a, b in zip(word1, word2):
            res += a + b
        return res + word1[len(word2):] if len(word1) > len(word2) else res + word2[len(word1):]
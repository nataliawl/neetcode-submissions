class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        re_list = [0] * (len(word1) + len(word2))
        i = 0
        j = 0
        while i < min(len(word1), len(word2)):
            re_list[j] = word1[i]
            re_list[j + 1] = word2[i]
            j += 2
            i += 1
        
        if len(word1) > len(word2):
            re_list[j: len(re_list)] = word1[i : len(word1)]
        elif len(word1) < len(word2):
            re_list[j: len(re_list)] = word2[i : len(word2)]

        return ''.join(re_list)
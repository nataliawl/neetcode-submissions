class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        len_1, len_2 = len(word1), len(word2)
        j = 0
        re_list = [0] * (len_1 + len_2)
        for i in range(max(len_1, len_2)):
            if i < len_1:
                re_list[j] = word1[i]
                j += 1
            if i < len_2:
                re_list[j] = word2[i]
                j += 1
        
        return ''.join(re_list)
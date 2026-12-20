class Solution(object):
    def longestCommonPrefix(self, word):
        prefix=""
        if not word:
            return prefix
        for i in range(len(word[0])):
            for j in range(1,len(word)):
                if i>=len(word[j]) or word[0][i]!=word[j][i]:
                    return prefix
            prefix+=word[0][i]
        return prefix

class Solution(object):
    def isPrefixOfWord(self, sentence, searchWord):
        for index, word in enumerate(sentence.split(),start = 1):
            if word.startswith(searchWord):
                return index
        return -1        
class Solution(object):
    def isPrefixOfWord(self, sentence, searchWord):
        """
        :type sentence: str
        :type searchWord: str
        :rtype: int
        """
        l = 0
        k = len(searchWord)
        r_i = 1
        if len(sentence) < k:
            return -1

        for r in range(len(sentence)):
            print(sentence[l: r+1], l, r)
            if sentence[l] == ' ' and l!=0:
                r_i += 1
            if r - l + 1 > k:
                l+=1
            if r - l + 1 == k and sentence[l:r+1] == searchWord and (sentence[l-1] == ' ' or l == 0):
                return r_i

        return -1


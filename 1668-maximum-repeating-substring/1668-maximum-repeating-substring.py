class Solution(object):
    def maxRepeating(self, sequence, word):
        """
        :type sequence: str
        :type word: str
        :rtype: int
        """
        max_k = len(sequence) // len(word)

        for k in range(max_k, 0, -1):
            if word * k in sequence:
                return k

        return 0
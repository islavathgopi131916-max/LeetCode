from collections import Counter


class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: int
        """
        counts = Counter(s)
        length = 0
        has_odd = False

        for freq in counts.values():
            length += (freq // 2) * 2
            if freq % 2 == 1:
                has_odd = True

        if has_odd:
            length += 1

        return length
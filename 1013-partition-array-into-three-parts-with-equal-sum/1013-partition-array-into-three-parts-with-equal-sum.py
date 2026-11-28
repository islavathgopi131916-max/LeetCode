class Solution(object):
    def canThreePartsEqualSum(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        total = sum(arr)
        if total % 3 != 0:
            return False

        target = total // 3
        running_sum = 0
        parts = 0

        # Stop before the last element so the third part stays non-empty
        for i in range(len(arr) - 1):
            running_sum += arr[i]
            if running_sum == target:
                parts += 1
                running_sum = 0
                if parts == 2:
                    return True

        return False
class Solution(object):
    def minSubsequence(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums.sort(reverse=True)
        total = sum(nums)
        sub_sum = 0
        result = []

        for num in nums:
            sub_sum += num
            result.append(num)
            if sub_sum > total - sub_sum:
                return result

        return result
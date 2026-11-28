class Solution(object):
    def minCostClimbingStairs(self, cost):
        """
        :type cost: List[int]
        :rtype: int
        """
        step_one = 0  # minimum cost from i + 1 to top
        step_two = 0  # minimum cost from i + 2 to top

        for i in range(len(cost) - 1, -1, -1):
            current = cost[i] + min(step_one, step_two)
            step_two = step_one
            step_one = current

        return min(step_one, step_two)
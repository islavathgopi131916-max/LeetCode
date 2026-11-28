class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        triangle = [[1]]

        for row_idx in range(1, numRows):
            prev_row = triangle[-1]
            row = [1]

            for col_idx in range(1, row_idx):
                row.append(prev_row[col_idx - 1] + prev_row[col_idx])

            row.append(1)
            triangle.append(row)

        return triangle
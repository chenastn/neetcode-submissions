class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        notes:
        initial thoughts are to use a bfs at each 0, only moving in up, down, left, and right directions,
        to set traversed values to 0

        we can keep two arrays along the x and y axis of our matrix that have markers determining whether to
        zero out that row or column

        if we space optimize this, use the first row and first column in place to determine if we need to zero out the
        inner elements of the matrix. we can first determine which rows and columns to zero, and zero them out.
        this zeroes out most of the matrix but not the first row and column,
        we can then zero out the first row if we need to and zero out the first column if we need to
        """
        x, y = len(matrix), len(matrix[0])
        zero = False

        for row in range(x):
            for col in range(y):
                if matrix[row][col] == 0:
                    matrix[0][col] = 0
                    if row > 0:
                        matrix[row][0] = 0
                    else:
                        zero = True

        for row in range(1, x):
            for col in range(1, y):
                if matrix[0][col] == 0 or matrix[row][0] == 0:
                    matrix[row][col] = 0

        if matrix[0][0] == 0:
            for row in range(x):
                matrix[row][0] = 0

        if zero:
            for col in range(y):
                matrix[0][col] = 0



class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
        notes:
        we know that in sudoku, for a board to be valid, there cannot be duplicate values in the
        row, column, or 3x3 square of that value. using this knowledge we can utilize the same logic
        as contains duplicate with the defaultdict set for the rows, columns, and squares. 

        ################################################
        def hasDuplicate(self, nums: List[int]) -> bool:
            seen = set()
            for num in nums:
                if num in seen:
                    return True
                seen.add(num)
            return False
        ################################################

        we can check in one pass, if a specific index is in the hashmap for the row, column or square
        if it is not in the set, then we can add that value to the set
        otherwise, we can immediately return false as we have found a duplicate value
        """

        col = defaultdict(set)
        row = defaultdict(set)
        sq = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".": continue
                if (board[r][c] in row[r] or board[r][c] in col[c] or board[r][c] in sq[(r // 3, c // 3)]):
                    return False

                col[c].add(board[r][c])
                row[r].add(board[r][c])
                sq[(r // 3, c // 3)].add(board[r][c])

        return True
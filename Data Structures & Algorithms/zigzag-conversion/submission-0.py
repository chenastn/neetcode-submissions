class Solution:
    def convert(self, s: str, numRows: int) -> str:
        '''
        notes:
        initial thoughts include modding the index by the numRows,
        we can count the number of jumps it takes to get from one char to the next in line
        this first and last rows can be calculated with (numRows - 1) * 2 --> we subtract one because of 0 indexing
        looking at the internal rows, we cannot use this formula since there is another set of characters for increasing and decreasing
        --> these intermediate decreasing characters can use the same formula (numRows - 1) * 2
        --> but increasing characters can be considered by decreasing the calculation by two, this is because we are traversing a "v" shape
        so when we move down the "v" we are actually moving down by two characters as we account for incresing and decreasing characters
        thus, calculation is ((numRows - 1) * 2) - (2 * current_row)
        '''
        if numRows == 1:
            return s

        r = ""

        for row in range(numRows):
            increment = (numRows - 1) * 2
            for i in range(row, len(s), increment):
                r += s[i]
                if row > 0 and row < numRows - 1 and (i + increment) - (2 * row) < len(s):
                    r += s[i + increment - (2 * row)]

        return r
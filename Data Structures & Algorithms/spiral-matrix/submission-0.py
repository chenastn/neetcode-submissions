class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        '''
        notes:
        intitial thoughts are to loop around the matrix in a spiral using iteration,
        then for edges and already seen indicies (which we can track with a seen set)
        we can alternate through moving right, down, left, then up
        --> this is space inefficient, o(nm) where n is the rows and m is the columns

        more efficient approach is to still loop right, down, left, then up
        but instead use left and right along with bottom and top boundaries
        --> this is more space efficient, o(1) for just the boundaries
        '''
        if not matrix or not matrix[0]:
            return []
            
        top, bottom = 0, len(matrix)
        left, right = 0, len(matrix[0])
        r = []

        while left < right and top < bottom:
            for i in range(left, right):
                r.append(matrix[top][i])
            top += 1
            for i in range(top, bottom):
                r.append(matrix[i][right - 1])
            right -= 1
            if left >= right or top >= bottom:
                break
            for i in range(right - 1, left - 1, -1):
                r.append(matrix[bottom - 1][i])
            bottom -= 1
            for i in range(bottom - 1, top - 1, -1):
                r.append(matrix[i][left])
            left += 1

        return r
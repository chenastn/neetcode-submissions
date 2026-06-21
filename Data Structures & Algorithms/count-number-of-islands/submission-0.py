class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        '''
        notes:
        we can treat each index as a vertex in a graph with adjacent vertices being edges to other vertices
        initial thought is to run bfs/dfs to mark seen indicies (using a seen set) representing land
        the amount of times we run bfs/dfs is the number of islands
        this works because bfs/dfs is guaranteed to mark all indicies representing land for each island
        '''
        d = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        islands = 0

        def dfs(row, index):
            if (row < 0 or index < 0 or row >= len(grid) or index >= len(grid[0]) or grid[row][index] == "0"):
                return

            grid[row][index] = "0"
            for dr, dc in d:
                dfs(row + dr, index + dc)

        for row in range(len(grid)):
            for index in range(len(grid[0])):
                if grid[row][index] == "1":
                    dfs(row, index)
                    islands += 1

        return islands
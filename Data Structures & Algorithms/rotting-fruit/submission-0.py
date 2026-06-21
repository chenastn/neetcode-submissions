class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        notes:
        we can simply start with bfs, initialized by the coordinates of initially rotting fruit
        the bfs will only move vertically and horizontally, incrementing a minutes return count for the number of times we empty our queue
        for each iteration, we add adjacent nodes to the queue and if the node we traverse to is a fresh fruit we rot it by decrementing it
        """
        minutes = 0
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        queue = deque([]) # construct queue
        fresh_oranges = 0
        rows, cols = len(grid), len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append([r, c])
                elif grid[r][c] == 1:
                    fresh_oranges += 1
        
        while queue and fresh_oranges > 0:
            minutes += 1

            for _ in range(len(queue)):
                r, c = queue.popleft()
                # check neighbors and add rotten oranges if applicable
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh_oranges -= 1
                        queue.append((nr, nc))
        
        if fresh_oranges != 0:
            return -1
        
        return minutes
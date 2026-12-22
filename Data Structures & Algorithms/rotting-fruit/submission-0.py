class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        count = 0
        minute = 0 
        queue = deque()
        
        dirs = [[-1, 0], [1, 0], [0, 1], [0, -1]]
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r, c))
                    
                if grid[r][c] == 1:
                    count += 1
        
        while queue and count > 0: 
            for i in range(len(queue)):
                r, c = queue.popleft()   
                        
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if (min(nr, nc) < 0 or nr >= ROWS or nc >= COLS or grid[nr][nc] != 1):
                        continue
                    count -= 1
                    grid[nr][nc] = 2
                    queue.append((nr, nc))
            minute += 1
        
        if count <= 0:
            return minute
        return -1 
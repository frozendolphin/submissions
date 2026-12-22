class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        N = len(grid)
        if grid[0][0] == 1 or grid[N - 1][N - 1] == 1:
            return -1
        queue = deque()
        visited = set()
        dirs = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
        queue.append((0, 0))
        visited.add((0, 0))
        length = 1

        while queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
                if r == N - 1 and c == N - 1:
                    return length
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if (min(nr, nc) < 0 or nr >= N or nc >= N or (nr, nc) in visited or grid[nr][nc] == 1):
                        continue
                    queue.append((nr, nc))
                    visited.add((nr, nc))
            length += 1
        
        return -1
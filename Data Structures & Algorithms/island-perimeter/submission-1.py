class Solution:

    def countPerimeter(self, grid: List[List[int]], i: int, j: int) -> int:
        borders = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        counts = 0
        for i_offset, j_offset in borders:
            curr_i = i + i_offset
            if curr_i < 0 or curr_i >= len(grid) or grid[curr_i][j] == 0:
                counts += 1
            curr_j = j + j_offset
            if curr_j < 0 or curr_j >= len(grid[0]) or grid[i][curr_j] == 0:
                counts += 1
        return counts

    def islandPerimeter(self, grid: List[List[int]]) -> int:
        perimeter = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    perimeter += self.countPerimeter(grid, i, j)
        return perimeter



        
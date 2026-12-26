class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            if not self.isValidRow(board, i):
                return False
            if not self.isValidCol(board, i):
                return False
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                if not self.isValidBox(board, i, j):
                    return False
        
        return True

    def isValidBox(self, board: List[List[str]], row: int, col: int) -> bool:
        seen = set()
        for i in range(row, row + 3):
            for j in range(col, col + 3):
                val = board[i][j]
                if val == '.':
                    continue
                if val in seen:
                    return False
                seen.add(val)
        return True

    def isValidCol(self, board: List[List[str]], col_idx: int) -> bool:
        seen = set()
        for i in range(len(board)):
            val = board[i][col_idx]
            if val == '.':
                continue
            if val in seen:
                return False
            seen.add(val)
        return True

    def isValidRow(self, board: List[List[str]], row_idx: int) -> bool:
        seen = set()
        for val in board[row_idx]:
            if val == '.':
                continue
            if val in seen:
                return False
            seen.add(val)
        return True



        
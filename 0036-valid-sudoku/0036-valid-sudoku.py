class Solution:
    def isValidSudoku(self, board):
        seen = set()
        for i in range(9):
            for j in range(9):
                v = board[i][j]
                if v == '.':
                    continue
                keys = [(i, v), (v, j),
                        (i//3, j//3, v)]
                for key in keys:
                    if key in seen:
                        return False
                    seen.add(key)
        return True
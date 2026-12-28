class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Track seen numbers for each row, column, and 3x3 square
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        squares = [set() for _ in range(9)] # index: (r // 3) * 3 + (c // 3)

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                
                # Calculate which 3x3 box this cell belongs to (0 to 8)
                sq_idx = (r // 3) * 3 + (c // 3)
                
                # If the number is already in the current row, col, or box, it's invalid
                if val in rows[r] or val in cols[c] or val in squares[sq_idx]:
                    return False
                
                # Otherwise, record it
                rows[r].add(val)
                cols[c].add(val)
                squares[sq_idx].add(val)
                
        return True
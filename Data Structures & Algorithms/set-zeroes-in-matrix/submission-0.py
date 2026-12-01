class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        # Tracks whether row 0 itself originally had a 0, avoiding overlap with matrix[0][0]
        rowZero = False

        # Pass 1: Record zero rows and columns inside row 0 and column 0
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0  # Mark column c to be zeroed later
                    if r > 0:
                        matrix[r][0] = 0  # Mark row r (for rows below row 0)
                    else:
                        rowZero = True  # Mark row 0 separately

        # Pass 2: Zero inner cells using the row 0 and column 0 markers
        for r in range(1, ROWS):
            for c in range(1, COLS):
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0

        # Pass 3: Zero column 0 last if matrix[0][0] was flagged
        if matrix[0][0] == 0:
            for r in range(ROWS):
                matrix[r][0] = 0

        # Zero row 0 last so its markers are not wiped out during earlier passes
        if rowZero:
            for c in range(COLS):
                matrix[0][c] = 0
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        steps = [len(matrix[0]), len(matrix) - 1] # Remaining steps for [horizontal, vertical] moves
        r, c, d = 0, -1, 0 # Start at row 0, col -1 (first right step lands at (0, 0)), direction 0 (right)
        while steps[d % 2]: # Continue while steps remain along the current axis (0 = horizontal, 1 = vertical)
            for i in range(steps[d % 2]): # Move step-by-step along the current direction
                r += directions[d][0] # Update row
                c += directions[d][1] # Update col
                res.append(matrix[r][c]) # Record current value
            steps[d % 2] -= 1 # Shrink remaining steps for this axis after finishing one leg
            d += 1 # Move to the next direction clockwise
            d %= 4 # Wrap direction index around 0..3
        return res
class CountSquares:

    def __init__(self):
        # Tracks how many times each (x, y) point has been added
        self.ptsCount = defaultdict(int)
        # Stores all added points (including duplicates) to iterate over
        self.pts = []

    def add(self, point: List[int]) -> None:
        # Increment frequency of this point; tuple is required because lists are unhashable
        self.ptsCount[tuple(point)] += 1
        self.pts.append(point)

    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point

        # Treat (px, py) and each candidate (x, y) as opposite corners (a diagonal)
        for x, y in self.pts:
            # Skip if width != height (not a square) or if side length is 0 (same x or y)
            if (abs(py - y) != abs(px - x)) or x == px or y == py:
                continue

            # The remaining two corners of this axis-aligned square are (x, py) and (px, y).
            # Multiply their counts to get all valid combinations for this diagonal (0 if missing).
            res += self.ptsCount.get((x, py), 0) * self.ptsCount.get((px, y), 0)

        return res
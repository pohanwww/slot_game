"""
Constants Definition
"""

# Symbol multiplier table
# key: symbol id, value: payout multiplier
SYMBOL_MULTIPLIERS: dict[int, float] = {
    0: 0.25,
    1: 0.55,
    2: 1,
    3: 3,
    4: 5,
}

# Winning patterns definition (column-major)
# Each pattern is a list of (col, row) coordinates
# All positions must have the same symbol to trigger a win
# Access: grid[col][row]
WINNING_PATTERNS: list[list[tuple[int, int]]] = [
    # Pattern 1: Top-left 2x2 (col 0,1, row 0,1)
    [(0, 0), (1, 0), (0, 1), (1, 1)],
    # Pattern 2: Top-right 2x2 (col 1,2, row 0,1)
    [(1, 0), (2, 0), (1, 1), (2, 1)],
    # Pattern 3: Bottom-left 2x2 (col 0,1, row 1,2)
    [(0, 1), (1, 1), (0, 2), (1, 2)],
    # Pattern 4: Bottom-right 2x2 (col 1,2, row 1,2)
    [(1, 1), (2, 1), (1, 2), (2, 2)],
    # Pattern 5: Full grid 3x3
    [
        (0, 0), (1, 0), (2, 0),
        (0, 1), (1, 1), (2, 1),
        (0, 2), (1, 2), (2, 2),
    ],
]

# Full grid bonus multiplier (Pattern 5)
FULL_GRID_BONUS_MULTIPLIER: int = 5

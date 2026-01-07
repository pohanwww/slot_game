"""
Core Game Logic
"""

from slot_game.constants import (
    FULL_GRID_BONUS_MULTIPLIER,
    SYMBOL_MULTIPLIERS,
    WINNING_PATTERNS,
)


def get_display_grid(
    reels: list[list[int]],
    indices: list[int],
) -> list[list[int]]:
    """
    Get the 3x3 display grid based on reel positions (column-major)

    Args:
        reels: Three reel symbol arrays, reels[col] represents the col-th reel
        indices: Starting index for each reel

    Returns:
        3x3 display result (column-major)
        grid[col] represents the three symbols displayed on the col-th reel [top, middle, bottom]
        Access: grid[col][row]

    Example:
        >>> reels = [[0, 1, 2], [3, 4, 0], [1, 2, 3]]
        >>> indices = [0, 0, 0]
        >>> get_display_grid(reels, indices)
        [[0, 1, 2], [3, 4, 0], [1, 2, 3]]
        # grid[0] = [0, 1, 2] -> Reel 0 displays [top, middle, bottom]
        # grid[1] = [3, 4, 0] -> Reel 1 displays [top, middle, bottom]
        # grid[2] = [1, 2, 3] -> Reel 2 displays [top, middle, bottom]
    """
    grid: list[list[int]] = []
    for col in range(3):
        reel = reels[col]
        column: list[int] = []
        for row in range(3):
            # Use modulo for wrap-around
            idx = (indices[col] + row) % len(reel)
            column.append(reel[idx])
        grid.append(column)
    return grid


def calculate_win(
    reels: list[list[int]],
    indices: list[int],
    bet: float,
) -> float:
    """
    Calculate the payout for a spin

    Rules:
    - If full grid (Pattern 5) wins: only pay bet × multiplier × 5, no additional 2x2 payouts
    - Otherwise: sum up all winning 2x2 patterns

    Args:
        reels: Three reel symbol arrays, reels[col] represents the col-th reel
        indices: Starting index for each reel
        bet: Bet amount

    Returns:
        Total payout amount

    Example:
        >>> reels = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]  # All symbol 0
        >>> indices = [0, 0, 0]
        >>> calculate_win(reels, indices, bet=100)
        # Full grid win, only pay Pattern 5
        # 100 × 0.25 × 5 = 125
    """
    grid = get_display_grid(reels, indices)

    # Check full grid (Pattern 5) first
    full_grid_pattern = WINNING_PATTERNS[4]
    full_grid_symbols = [grid[col][row] for col, row in full_grid_pattern]

    if len(set(full_grid_symbols)) == 1:
        # Full grid win, only pay full grid bonus
        symbol = full_grid_symbols[0]
        multiplier = SYMBOL_MULTIPLIERS[symbol]
        return bet * multiplier * FULL_GRID_BONUS_MULTIPLIER

    # No full grid, check Patterns 1-4 and sum up
    total_win = 0.0
    for pattern in WINNING_PATTERNS[:4]:
        symbols = [grid[col][row] for col, row in pattern]

        if len(set(symbols)) == 1:
            symbol = symbols[0]
            multiplier = SYMBOL_MULTIPLIERS[symbol]
            total_win += bet * multiplier

    return total_win

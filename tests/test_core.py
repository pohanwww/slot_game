"""
Core Logic Tests
"""

import pytest

from slot_game import calculate_win, get_display_grid


class TestGetDisplayGrid:
    """Tests for get_display_grid function"""

    def test_basic_grid(self):
        """Basic display test"""
        reels = [[0, 1, 2], [3, 4, 0], [1, 2, 3]]
        indices = [0, 0, 0]
        grid = get_display_grid(reels, indices)

        # column-major: grid[col] = [top, middle, bottom] for that reel
        assert grid == [
            [0, 1, 2],  # Reel 0
            [3, 4, 0],  # Reel 1
            [1, 2, 3],  # Reel 2
        ]

    def test_with_offset(self):
        """Display test with offset"""
        reels = [[0, 1, 2, 3], [4, 0, 1, 2], [3, 4, 0, 1]]
        indices = [1, 2, 0]
        grid = get_display_grid(reels, indices)

        # Reel 0 from index 1: [1, 2, 3]
        # Reel 1 from index 2: [1, 2, 4] (wrap around)
        # Reel 2 from index 0: [3, 4, 0]
        assert grid == [
            [1, 2, 3],
            [1, 2, 4],
            [3, 4, 0],
        ]

    def test_wrap_around(self):
        """Wrap around test"""
        reels = [[0, 1, 2], [3, 4, 0], [1, 2, 3]]
        indices = [2, 2, 2]
        grid = get_display_grid(reels, indices)

        # Reel 0 from index 2: [2, 0, 1] (wrap around)
        # Reel 1 from index 2: [0, 3, 4] (wrap around)
        # Reel 2 from index 2: [3, 1, 2] (wrap around)
        assert grid == [
            [2, 0, 1],
            [0, 3, 4],
            [3, 1, 2],
        ]


class TestCalculateWin:
    """Tests for calculate_win function"""

    def test_no_win(self):
        """No win case"""
        reels = [[0, 1, 2], [1, 2, 3], [2, 3, 4]]
        indices = [0, 0, 0]
        win = calculate_win(reels, indices, bet=100)
        assert win == 0

    def test_top_left_pattern(self):
        """Top-left 2x2 win"""
        # Top-left 2x2 all symbol 2 (multiplier=1)
        # Display:
        #   2 2 0
        #   2 2 0
        #   0 0 0
        reels = [[2, 2, 0], [2, 2, 0], [0, 0, 0]]
        indices = [0, 0, 0]
        win = calculate_win(reels, indices, bet=100)
        assert win == pytest.approx(100)  # 100 × 1

    def test_full_grid_pattern(self):
        """Full grid win (Pattern 5) - only pays full grid, no 2x2 stacking"""
        # All symbol 0 (multiplier=0.25)
        reels = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        indices = [0, 0, 0]
        win = calculate_win(reels, indices, bet=100)
        # Full grid only pays: 100 × 0.25 × 5 = 125
        assert win == pytest.approx(125)

    def test_multiple_patterns(self):
        """Multiple patterns win"""
        # Top two rows all symbol 1, triggers top-left and top-right 2x2
        # Display:
        #   1 1 1
        #   1 1 1
        #   0 0 0
        reels = [[1, 1, 0], [1, 1, 0], [1, 1, 0]]
        indices = [0, 0, 0]
        win = calculate_win(reels, indices, bet=100)
        # Pattern 1 (top-left): 100 × 0.55 = 55
        # Pattern 2 (top-right): 100 × 0.55 = 55
        # Total: 110
        assert win == pytest.approx(110)

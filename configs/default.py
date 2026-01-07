"""
Default Reel Configuration

Target: RTP = 0.95, Win Rate >= 55%
"""

# Found by genetic algorithm search
DEFAULT_REELS: list[list[int]] = [
    # Reel 0: n0=46, n1=6, n2=2, n3=9, n4=11
    [0] * 46 + [1] * 6 + [2] * 2 + [3] * 9 + [4] * 11,
    # Reel 1: same as Reel 0
    [0] * 46 + [1] * 6 + [2] * 2 + [3] * 9 + [4] * 11,
    # Reel 2: same as Reel 0
    [0] * 46 + [1] * 6 + [2] * 2 + [3] * 9 + [4] * 11,
]

# Result: RTP = 95.02%, Win Rate = 61.24%

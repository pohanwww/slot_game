"""
Reel Configuration Analyzer
"""

from slot_game.core import calculate_win
from slot_game.models import AnalysisResult


def analyze_reels(reels: list[list[int]]) -> AnalysisResult:
    """
    Analyze reel configuration for RTP and win rate (exhaustive method)

    Args:
        reels: Three reel symbol arrays

    Returns:
        AnalysisResult containing RTP, win rate, and other statistics
    """
    len0, len1, len2 = len(reels[0]), len(reels[1]), len(reels[2])
    total_combinations = len0 * len1 * len2

    win_count = 0
    total_payout = 0.0

    for i in range(len0):
        for j in range(len1):
            for k in range(len2):
                payout = calculate_win(reels, [i, j, k], bet=1.0)
                if payout > 0:
                    win_count += 1
                total_payout += payout

    rtp = total_payout / total_combinations
    win_rate = win_count / total_combinations

    return AnalysisResult(
        rtp=rtp,
        win_rate=win_rate,
        total_combinations=total_combinations,
        win_count=win_count,
    )

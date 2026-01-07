"""
Analysis Result Model
"""

from dataclasses import dataclass


@dataclass
class AnalysisResult:
    """Analysis result"""

    rtp: float  # Return to Player (0.95 means 95%)
    win_rate: float  # Win rate (0.55 means 55%)
    total_combinations: int  # Total number of combinations
    win_count: int  # Number of winning combinations

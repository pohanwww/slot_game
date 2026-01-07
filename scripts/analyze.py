"""
Analyze reel configuration for RTP and win rate
"""

import sys
from pathlib import Path

# Add root directory to path for configs import
sys.path.insert(0, str(Path(__file__).parent.parent))

from configs.default import DEFAULT_REELS

from slot_game import analyze_reels


def main():
    print("=== Reel Configuration Analysis ===\n")

    # Display configuration
    print("Reel Configuration:")
    for i, reel in enumerate(DEFAULT_REELS):
        print(f"  Reel {i}: {reel}")
    print()

    # Analyze
    result = analyze_reels(DEFAULT_REELS)

    # Display results
    print("Analysis Results:")
    print(f"  RTP:              {result.rtp:.4f} ({result.rtp:.2%})")
    print(f"  Win Rate:         {result.win_rate:.4f} ({result.win_rate:.2%})")
    print(f"  Total Combos:     {result.total_combinations:,}")
    print(f"  Winning Combos:   {result.win_count:,}")


if __name__ == "__main__":
    main()

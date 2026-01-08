"""
Analyze reel configuration for RTP and win rate

Usage:
    uv run python scripts/analyze.py                  # use default (default)
    uv run python scripts/analyze.py genetic_search   # use genetic_search
    uv run python scripts/analyze.py grid_1           # use grid_1
    ...
    uv run python scripts/analyze.py grid_8           # use grid_8
"""

import sys
from pathlib import Path

# Add root directory to path for configs import
sys.path.insert(0, str(Path(__file__).parent.parent))

from configs.reels import (
    DEFAULT_REELS,
    GENETIC_SEARCH_REELS,
    GRID_1_REELS,
    GRID_2_REELS,
    GRID_3_REELS,
    GRID_4_REELS,
    GRID_5_REELS,
    GRID_6_REELS,
    GRID_7_REELS,
    GRID_8_REELS,
)

from slot_game import analyze_reels

CONFIGS = {
    "default": DEFAULT_REELS,
    "genetic_search": GENETIC_SEARCH_REELS,
    "grid_1": GRID_1_REELS,
    "grid_2": GRID_2_REELS,
    "grid_3": GRID_3_REELS,
    "grid_4": GRID_4_REELS,
    "grid_5": GRID_5_REELS,
    "grid_6": GRID_6_REELS,
    "grid_7": GRID_7_REELS,
    "grid_8": GRID_8_REELS,
}


def main():
    # Parse config name from command line
    config_name = sys.argv[1] if len(sys.argv) > 1 else "default"
    
    if config_name not in CONFIGS:
        print(f"Unknown config: {config_name}")
        print(f"Available configs: {', '.join(CONFIGS.keys())}")
        sys.exit(1)
    
    reels = CONFIGS[config_name]
    
    print(f"=== Reel Configuration Analysis ({config_name}) ===\n")

    # Display configuration
    print("Reel Configuration:")
    for i, reel in enumerate(reels):
        print(f"  Reel {i}: {reel}")
    print()

    # Analyze
    result = analyze_reels(reels)

    # Display results
    print("Analysis Results:")
    print(f"  RTP:              {result.rtp:.4f} ({result.rtp:.2%})")
    print(f"  Win Rate:         {result.win_rate:.4f} ({result.win_rate:.2%})")
    print(f"  Total Combos:     {result.total_combinations:,}")
    print(f"  Winning Combos:   {result.win_count:,}")


if __name__ == "__main__":
    main()

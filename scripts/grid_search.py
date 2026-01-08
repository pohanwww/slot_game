"""
Grid Search for Optimal Reel Configuration

Target: RTP ≈ 0.95, Win Rate >= 55%
"""

import sys
import time
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from slot_game import AnalysisResult, analyze_reels


@dataclass
class SearchResult:
    """Search result"""

    n0: int
    n1: int
    n2: int
    n3: int
    n4: int
    analysis: AnalysisResult

    @property
    def reel(self) -> list[int]:
        """Generate reel configuration"""
        return (
            [0] * self.n0
            + [1] * self.n1
            + [2] * self.n2
            + [3] * self.n3
            + [4] * self.n4
        )

    def __str__(self) -> str:
        return (
            f"n0={self.n0}, n1={self.n1}, n2={self.n2}, n3={self.n3}, n4={self.n4} | "
            f"RTP={self.analysis.rtp:.4f} ({self.analysis.rtp:.2%}), "
            f"Win Rate={self.analysis.win_rate:.4f} ({self.analysis.win_rate:.2%})"
        )


def build_reels(n0: int, n1: int, n2: int, n3: int, n4: int) -> list[list[int]]:
    """Build three identical reels"""
    reel = [0] * n0 + [1] * n1 + [2] * n2 + [3] * n3 + [4] * n4
    return [reel.copy(), reel.copy(), reel.copy()]


def search(
    target_rtp: float = 0.95,
    rtp_tolerance: float = 0.01,
    min_win_rate: float = 0.55,
) -> list[SearchResult]:
    """
    Grid search for configurations meeting criteria

    Args:
        target_rtp: Target RTP
        rtp_tolerance: RTP tolerance
        min_win_rate: Minimum win rate

    Returns:
        List of configurations meeting criteria
    """
    # Search ranges
    n0_range = range(25, 51)  # Symbol 0: 25~50
    n1_range = range(2, 8)    # Symbol 1: 2~7
    n2_range = range(2, 8)    # Symbol 2: 2~7
    n3_range = range(2, 8)    # Symbol 3: 2~7
    n4_range = range(5, 16)   # Symbol 4: 5~15

    total = (
        len(n0_range) * len(n1_range) * len(n2_range) * len(n3_range) * len(n4_range)
    )
    print(f"Search space: {total:,} combinations")
    print(f"Target: RTP = {target_rtp:.2%} ± {rtp_tolerance:.2%}, Win Rate >= {min_win_rate:.2%}")
    print("-" * 60)

    results: list[SearchResult] = []
    checked = 0

    for n0 in n0_range:
        for n1 in n1_range:
            for n2 in n2_range:
                for n3 in n3_range:
                    for n4 in n4_range:
                        checked += 1
                        if checked % 5000 == 0:
                            print(f"Progress: {checked:,}/{total:,} ({checked/total:.1%})")

                        reels = build_reels(n0, n1, n2, n3, n4)
                        analysis = analyze_reels(reels)

                        # Check if criteria are met
                        rtp_ok = abs(analysis.rtp - target_rtp) <= rtp_tolerance
                        win_rate_ok = analysis.win_rate >= min_win_rate

                        if rtp_ok and win_rate_ok:
                            result = SearchResult(
                                n0=n0, n1=n1, n2=n2, n3=n3, n4=n4, analysis=analysis
                            )
                            results.append(result)

    return results


def main():
    print("=== Grid Search for Optimal Configuration ===\n")

    start_time = time.time()
    results = search()
    elapsed_time = time.time() - start_time

    print("-" * 60)
    print(f"\nFound {len(results)} configurations meeting criteria:\n")

    # Sort by distance from target RTP
    results.sort(key=lambda r: abs(r.analysis.rtp - 0.95))

    for i, r in enumerate(results[:20], 1):  # Show top 20 only
        print(f"{i:2}. {r}")

    if len(results) > 20:
        print(f"\n... {len(results) - 20} more")

    # Display best configuration's reel
    if results:
        best = results[0]
        print("\n" + "=" * 60)
        print("Best Configuration:")
        print(f"  Reel: {best.reel}")
        print(f"  Length: {len(best.reel)}")
        print(f"  RTP:  {best.analysis.rtp:.4f} ({best.analysis.rtp:.2%})")
        print(f"  Win Rate: {best.analysis.win_rate:.4f} ({best.analysis.win_rate:.2%})")

    print("\n" + "=" * 60)
    print(f"Total time: {elapsed_time:.2f} seconds")


if __name__ == "__main__":
    main()


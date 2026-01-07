# Slot Game

## Goal

Design a slot game reel configuration that meets the following requirements:

- **RTP (Return to Player)**: 95%
- **Win Rate**: >= 55%
- **Display**: 3 columns × 3 rows
- **Symbols**: 5 types with multipliers `{0: 0.25, 1: 0.55, 2: 1, 3: 3, 4: 5}`

## Features

- 5 winning patterns (4 corner 2×2 + 1 full grid 3×3)
- Full grid win pays 5× bonus, excludes 2×2 payouts
- Exhaustive analyzer for precise RTP and win rate calculation
- Grid search and genetic algorithm for configuration optimization

## Winning Patterns

```
Pattern 1:     Pattern 2:     Pattern 3:     Pattern 4:     Pattern 5:
■ ■ ·          · ■ ■          · · ·          · · ·          ■ ■ ■
■ ■ ·          · ■ ■          ■ ■ ·          · ■ ■          ■ ■ ■
· · ·          · · ·          ■ ■ ·          · ■ ■          ■ ■ ■
(top-left)     (top-right)    (bottom-left)  (bottom-right) (full, 5× bonus)
```

## Project Structure

```
slot_game/
├── configs/              # Reel configurations
│   └── default.py
├── scripts/              # Executable scripts
│   ├── analyze.py
│   ├── search.py
│   └── genetic_search.py
├── src/slot_game/        # Main package
│   ├── analyzer.py
│   ├── constants.py
│   ├── core.py
│   └── models/
└── tests/
```

## Usage

```bash
# Install dependencies
uv sync

# Analyze current configuration
uv run python scripts/analyze.py

# Grid search (exhaustive)
uv run python scripts/search.py

# Genetic algorithm search
uv run python scripts/genetic_search.py

# Run tests
uv run pytest
```

## Development Process

### Step 1: Core Logic

Built the core `calculate_win()` function:
- Input: 3 reels + 3 indices + bet amount
- Output: payout for this spin
- Checks all 5 winning patterns and calculates total payout

### Step 2: Analyzer

Built `analyze_reels()` function using exhaustive enumeration:
- Iterates all possible (i, j, k) combinations
- Calculates RTP = total_payout / total_combinations
- Calculates win_rate = win_count / total_combinations

### Step 3: Manual Exploration

Tested different configurations manually and discovered patterns:
- **Symbol 0** (lowest multiplier): More consecutive → higher win rate
- **Symbol 4** (highest multiplier): More consecutive → higher RTP
- **Symbols 1, 2, 3**: Middle ground, less impactful

Key insight: Win rate depends on **consecutive identical symbols** on each reel, not just symbol counts.

### Step 4: Grid Search

Implemented grid search over 5 parameters (n0, n1, n2, n3, n4):
- Search space: ~26,000 combinations
- Filter: RTP = 95% ± 1%, Win Rate >= 55%

### Step 5: Genetic Algorithm

When search space is too large (e.g., 3 different reels = 15 parameters), used genetic algorithm:
- Chromosome: 15 genes (5 symbols × 3 reels)
- Fitness: minimize |RTP - 0.95| + penalty(win_rate < 0.55)
- Operators: two-point crossover, small mutation (±1~3)

### Step 6: Result

Found optimal configuration:
```
n0=46, n1=6, n2=2, n3=9, n4=11
RTP:      95.02%
Win Rate: 61.24%
```

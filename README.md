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
│   └── reels.py
├── scripts/              # Executable scripts
│   ├── analyze.py
│   ├── grid_search.py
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

# Analyze configuration
uv run python scripts/analyze.py                  # use default
uv run python scripts/analyze.py default          # use default
uv run python scripts/analyze.py genetic_search   # use genetic_search
uv run python scripts/analyze.py grid_1           # use grid_1
...
uv run python scripts/analyze.py grid_8           # use grid_8

# Grid search (exhaustive)
uv run python scripts/grid_search.py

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

### Step 2: Analyzer

Built `analyze_reels()` function using exhaustive enumeration:
- Iterates all possible (i, j, k) combinations
- Calculates RTP = total_payout / total_combinations
- Calculates win_rate = win_count / total_combinations

### Step 3: Manual Exploration

Assume all the reels are same length.

Tested different configurations manually and discovered patterns:
- **Symbol 0** (lowest multiplier): More consecutive → higher win rate
- **Symbol 4** (highest multiplier): More consecutive → higher RTP
- **Symbols 1, 2, 3**: Middle ground, less impactful

### Step 4: Grid Search

First, define the search range for each symbol count based on manual exploration insights:
- n0 (Symbol 0): 25~50
- n1 (Symbol 1): 2~7
- n2 (Symbol 2): 2~7
- n3 (Symbol 3): 2~7
- n4 (Symbol 4): 5~15

Implemented grid search over 5 parameters (n0, n1, n2, n3, n4):
- Search space: 61,776 combinations
- Filter: RTP = 95% ± 1%, Win Rate >= 55%
- Found: exhaustive search is time-consuming for larger search spaces
- Same search range is used for genetic algorithm search

### Step 5: Genetic Algorithm

Used genetic algorithm to explore search space more efficiently:
- Chromosome: 5 genes (n0, n1, n2, n3, n4)
- Fitness: minimize |RTP - 0.95| + penalty(win_rate < 0.55)
- Operators: two-point crossover, small mutation (±1~3)

### Step 6: Result

| Config | n0 | n1 | n2 | n3 | n4 | RTP | Win Rate |
|--------|----|----|----|----|-----|------|----------|
| grid_1 | 36 | 5 | 2 | 2 | 9 | 95.00% | 65.97% |
| grid_2 | 38 | 3 | 2 | 6 | 9 | 95.00% | 64.47% |
| grid_3 | 41 | 2 | 6 | 3 | 10 | 95.00% | 65.35% |
| grid_4 | 31 | 3 | 4 | 5 | 9 | 95.00% | 58.31% |
| grid_5 | 42 | 2 | 5 | 4 | 10 | 95.00% | 65.68% |
| grid_6 | 39 | 2 | 3 | 7 | 9 | 95.00% | 64.02% |
| grid_7 | 35 | 2 | 7 | 6 | 10 | 95.00% | 57.53% |
| grid_8 | 44 | 3 | 4 | 3 | 10 | 95.00% | 67.76% |
| genetic_search | 39 | 2 | 3 | 7 | 9 | 95.00% | 64.02% |

**Execution Time:**

| Method | Evaluations | Time |
|--------|-------------|------|
| Grid Search | 61,776 | 29827.28s (~8.3 hr) |
| Genetic Algorithm | 5,000 | 1789.63s (~30 min) |

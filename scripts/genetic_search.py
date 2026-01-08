"""
Genetic Algorithm Search for Optimal Reel Configuration

Target: RTP ≈ 0.95, Win Rate >= 55%
"""

import random
import sys
import time
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from deap import algorithms, base, creator, tools

from slot_game import AnalysisResult, analyze_reels

# ===== Configuration =====
TARGET_RTP = 0.95
MIN_WIN_RATE = 0.55

# Symbol count ranges [min, max] (same as grid_search.py)
PARAM_RANGES = {
    "n0": (25, 51),  # Symbol 0: 25~50
    "n1": (2, 8),    # Symbol 1: 2~7
    "n2": (2, 8),    # Symbol 2: 2~7
    "n3": (2, 8),    # Symbol 3: 2~7
    "n4": (5, 16),   # Symbol 4: 5~15
}

# Genetic algorithm parameters
POPULATION_SIZE = 100   # Population size
N_GENERATIONS = 50      # Number of generations
CROSSOVER_PROB = 0.7    # Crossover probability
MUTATION_PROB = 0.2     # Mutation probability
TOURNAMENT_SIZE = 3     # Tournament selection size


@dataclass
class ReelConfig:
    """Reel configuration (identical reels)"""

    n0: int  # Symbol 0 count
    n1: int  # Symbol 1 count
    n2: int  # Symbol 2 count
    n3: int  # Symbol 3 count
    n4: int  # Symbol 4 count

    def to_reels(self) -> list[list[int]]:
        """Convert to reels format (3 identical reels)"""
        reel = (
            [0] * self.n0
            + [1] * self.n1
            + [2] * self.n2
            + [3] * self.n3
            + [4] * self.n4
        )
        return [reel.copy(), reel.copy(), reel.copy()]


def individual_to_config(individual: list[int]) -> ReelConfig:
    """Convert individual to ReelConfig"""
    return ReelConfig(
        n0=individual[0],
        n1=individual[1],
        n2=individual[2],
        n3=individual[3],
        n4=individual[4],
    )


def evaluate(individual: list[int]) -> tuple[float]:
    """
    Fitness function

    Goal: Minimize |RTP - 0.95| + win rate penalty
    """
    config = individual_to_config(individual)
    reels = config.to_reels()

    # Ensure each reel has at least 3 symbols
    for reel in reels:
        if len(reel) < 3:
            return (1000.0,)  # Penalize invalid configuration

    result = analyze_reels(reels)

    # RTP error
    rtp_error = abs(result.rtp - TARGET_RTP)

    # Win rate penalty (when below target)
    win_rate_penalty = 0.0
    if result.win_rate < MIN_WIN_RATE:
        win_rate_penalty = (MIN_WIN_RATE - result.win_rate) * 10

    # Total fitness (lower is better)
    fitness = rtp_error + win_rate_penalty

    return (fitness,)


def create_individual() -> list[int]:
    """Randomly create an individual (5 genes for n0, n1, n2, n3, n4)"""
    individual = []
    for symbol in range(5):  # 5 symbols
        key = f"n{symbol}"
        min_val, max_val = PARAM_RANGES[key]
        individual.append(random.randint(min_val, max_val))
    return individual


def mutate(individual: list[int], indpb: float = 0.1) -> tuple[list[int]]:
    """Mutation: randomly change some genes"""
    for i in range(len(individual)):
        if random.random() < indpb:
            symbol = i % 5
            key = f"n{symbol}"
            min_val, max_val = PARAM_RANGES[key]
            # Small mutation ±1~3
            delta = random.randint(-3, 3)
            individual[i] = max(min_val, min(max_val, individual[i] + delta))
    return (individual,)


def setup_toolbox() -> base.Toolbox:
    """Setup DEAP toolbox"""
    # Create fitness type (minimization)
    creator.create("FitnessMin", base.Fitness, weights=(-1.0,))
    creator.create("Individual", list, fitness=creator.FitnessMin)

    toolbox = base.Toolbox()

    # Register individual and population creation functions
    toolbox.register("individual", tools.initIterate, creator.Individual, create_individual)
    toolbox.register("population", tools.initRepeat, list, toolbox.individual)

    # Register genetic operators
    toolbox.register("evaluate", evaluate)
    toolbox.register("mate", tools.cxTwoPoint)  # Two-point crossover
    toolbox.register("mutate", mutate, indpb=0.15)
    toolbox.register("select", tools.selTournament, tournsize=TOURNAMENT_SIZE)

    return toolbox


def main():
    print("=== Genetic Algorithm Search ===\n")
    print(f"Target: RTP = {TARGET_RTP:.2%}, Win Rate >= {MIN_WIN_RATE:.2%}")
    print(f"Population: {POPULATION_SIZE}, Generations: {N_GENERATIONS}")
    print("-" * 60)

    start_time = time.time()

    random.seed(42)
    toolbox = setup_toolbox()

    # Create initial population
    population = toolbox.population(n=POPULATION_SIZE)

    # Statistics
    stats = tools.Statistics(lambda ind: ind.fitness.values)
    stats.register("min", lambda x: min(x)[0])
    stats.register("avg", lambda x: sum(v[0] for v in x) / len(x))

    # Hall of fame (keep best individuals)
    hof = tools.HallOfFame(10)

    # Run evolution
    print("\nStarting evolution...")
    population, logbook = algorithms.eaSimple(
        population,
        toolbox,
        cxpb=CROSSOVER_PROB,
        mutpb=MUTATION_PROB,
        ngen=N_GENERATIONS,
        stats=stats,
        halloffame=hof,
        verbose=True,
    )

    # Display results
    print("\n" + "=" * 60)
    print("Best Configurations (Top 5):\n")

    for i, ind in enumerate(hof[:5], 1):
        config = individual_to_config(ind)
        reels = config.to_reels()
        result = analyze_reels(reels)

        print(f"#{i} Fitness: {ind.fitness.values[0]:.6f}")
        print(f"   n0={config.n0}, n1={config.n1}, n2={config.n2}, n3={config.n3}, n4={config.n4}")
        print(f"   RTP:      {result.rtp:.4f} ({result.rtp:.2%})")
        print(f"   Win Rate: {result.win_rate:.4f} ({result.win_rate:.2%})")
        print(f"   Reel: {reels[0]} (length {len(reels[0])})")
        print()

    # Check if target is met
    best = hof[0]
    config = individual_to_config(best)
    reels = config.to_reels()
    result = analyze_reels(reels)

    if abs(result.rtp - TARGET_RTP) <= 0.01 and result.win_rate >= MIN_WIN_RATE:
        print("✅ Found configuration meeting criteria!")
    else:
        print("⚠️ No configuration fully meets criteria. Try increasing generations or adjusting parameters.")

    elapsed_time = time.time() - start_time
    print("\n" + "=" * 60)
    print(f"Total time: {elapsed_time:.2f} seconds")


if __name__ == "__main__":
    main()

"""
Genetic Algorithm Search for Optimal Reel Configuration

Target: RTP ≈ 0.95, Win Rate >= 55%
"""

import random
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from deap import algorithms, base, creator, tools

from slot_game import AnalysisResult, analyze_reels

# ===== Configuration =====
TARGET_RTP = 0.95
MIN_WIN_RATE = 0.55

# Symbol count ranges [min, max]
PARAM_RANGES = {
    "n0": (15, 50),  # Symbol 0
    "n1": (2, 15),   # Symbol 1
    "n2": (2, 10),   # Symbol 2
    "n3": (2, 10),   # Symbol 3
    "n4": (3, 20),   # Symbol 4
}

# Genetic algorithm parameters
POPULATION_SIZE = 100   # Population size
N_GENERATIONS = 50      # Number of generations
CROSSOVER_PROB = 0.7    # Crossover probability
MUTATION_PROB = 0.2     # Mutation probability
TOURNAMENT_SIZE = 3     # Tournament selection size


@dataclass
class ReelConfig:
    """Reel configuration"""

    # Reel 0
    n0_r0: int
    n1_r0: int
    n2_r0: int
    n3_r0: int
    n4_r0: int
    # Reel 1
    n0_r1: int
    n1_r1: int
    n2_r1: int
    n3_r1: int
    n4_r1: int
    # Reel 2
    n0_r2: int
    n1_r2: int
    n2_r2: int
    n3_r2: int
    n4_r2: int

    def to_reels(self) -> list[list[int]]:
        """Convert to reels format"""
        reel0 = (
            [0] * self.n0_r0
            + [1] * self.n1_r0
            + [2] * self.n2_r0
            + [3] * self.n3_r0
            + [4] * self.n4_r0
        )
        # Using identical reels for simplicity
        return [reel0] * 3


def individual_to_config(individual: list[int]) -> ReelConfig:
    """Convert individual to ReelConfig"""
    return ReelConfig(
        n0_r0=individual[0],
        n1_r0=individual[1],
        n2_r0=individual[2],
        n3_r0=individual[3],
        n4_r0=individual[4],
        n0_r1=individual[5],
        n1_r1=individual[6],
        n2_r1=individual[7],
        n3_r1=individual[8],
        n4_r1=individual[9],
        n0_r2=individual[10],
        n1_r2=individual[11],
        n2_r2=individual[12],
        n3_r2=individual[13],
        n4_r2=individual[14],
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
    """Randomly create an individual (15 genes for 3 reels × 5 symbols)"""
    individual = []
    for _ in range(3):  # 3 reels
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
        print(f"   RTP:      {result.rtp:.4f} ({result.rtp:.2%})")
        print(f"   Win Rate: {result.win_rate:.4f} ({result.win_rate:.2%})")
        print(f"   Reel 0: {reels[0]} (length {len(reels[0])})")
        print(f"   Reel 1: {reels[1]} (length {len(reels[1])})")
        print(f"   Reel 2: {reels[2]} (length {len(reels[2])})")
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


if __name__ == "__main__":
    main()

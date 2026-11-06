"""Parallel, synchronous cellular optimization on a toroidal grid."""
from concurrent.futures import ProcessPoolExecutor
import random

USN = "1BM24CS005"
SIDE, DIM, STEPS, WORKERS = 6, 2, 100, 4
LOW, HIGH = -5.0, 5.0


def fitness(x):
    return sum(v * v for v in x)


def update_cell(task):
    index, step, seed, grid = task
    rng = random.Random(seed + step * SIDE * SIDE + index)
    row, col = divmod(index, SIDE)
    # Von Neumann neighborhood, with wraparound at the edges.
    neighbors = [index, ((row - 1) % SIDE) * SIDE + col,
                 ((row + 1) % SIDE) * SIDE + col,
                 row * SIDE + (col - 1) % SIDE,
                 row * SIDE + (col + 1) % SIDE]
    guide = min((grid[j] for j in neighbors), key=fitness)
    current = grid[index]
    sigma = 0.5 * (1 - step / STEPS) + 0.001
    proposal = [max(LOW, min(HIGH, current[d]
                + rng.random() * (guide[d] - current[d])
                + rng.gauss(0, sigma))) for d in range(DIM)]
    return proposal if fitness(proposal) < fitness(current) else current


def optimize(seed=42):
    rng = random.Random(seed)
    grid = [[rng.uniform(LOW, HIGH) for _ in range(DIM)]
            for _ in range(SIDE * SIDE)]
    history = [(0, fitness(min(grid, key=fitness)))]
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        for step in range(1, STEPS + 1):
            # Workers read the old grid; commit all new states together.
            tasks = [(i, step, seed, grid) for i in range(len(grid))]
            grid = list(pool.map(update_cell, tasks, chunksize=3))
            if step % 20 == 0:
                history.append((step, fitness(min(grid, key=fitness))))
    return min(grid, key=fitness), history


def main():
    best, history = optimize()
    print("USN:", USN)
    print("Parallel Cellular Algorithm")
    print("Minimize f(x, y) = x^2 + y^2 in [-5, 5]^2")
    print(f"Grid={SIDE}x{SIDE}, workers={WORKERS}, synchronous updates")
    print("Neighborhood: self, north, south, east, west; wraparound")
    print("Seed=42")
    for step, score in history:
        print(f"Iteration {step:3d}: best fitness = {score:.10e}")
    print("Best position:", ", ".join(f"{v:.8f}" for v in best))
    print(f"Minimum fitness: {fitness(best):.10e}")


if __name__ == "__main__":
    main()

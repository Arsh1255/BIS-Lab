"""Maximize f(x) = x * (31 - x), with a five-bit chromosome."""
import random

USN = "1BM24CS005"
SIZE, BITS, GENERATIONS = 40, 5, 60
PC, PM = 0.8, 0.02


def fitness(x):
    return x * (31 - x)


def optimize(seed=42):
    rng = random.Random(seed)
    population = [rng.randrange(32) for _ in range(SIZE)]
    best = max(population, key=fitness)
    history = []
    for generation in range(GENERATIONS + 1):
        candidate = max(population, key=fitness)
        if fitness(candidate) > fitness(best):
            best = candidate
        if generation % 10 == 0:
            history.append((generation, fitness(best)))
        if generation == GENERATIONS:
            break
        # Elitism keeps the best chromosome in the next generation.
        children = [best]
        while len(children) < SIZE:
            a, b = rng.choices(population,
                               weights=[fitness(x) + 1
                                        for x in population], k=2)
            if rng.random() < PC:
                cut = rng.randrange(1, BITS)
                mask = (1 << cut) - 1
                child = (a & ~mask) | (b & mask)
            else:
                child = a
            for bit in range(BITS):
                if rng.random() < PM:
                    child ^= 1 << bit
            children.append(child)
        population = children
    return best, history


def main():
    best, history = optimize()
    print("USN:", USN)
    print("Genetic Algorithm")
    print("Maximize f(x) = x * (31 - x), x in {0, ..., 31}")
    print(f"Population={SIZE}, crossover={PC}, mutation/bit={PM}")
    print("Seed=42")
    for generation, score in history:
        print(f"Generation {generation:2d}: best fitness = {score}")
    print(f"Best chromosome: {best:05b}")
    print(f"Best x: {best}; maximum fitness: {fitness(best)}")


if __name__ == "__main__":
    main()

"""Express two DNA-like genes as coordinates; minimize their sphere value."""
import random

USN = "1BM24CS005"
DNA = "ACGT"
POP, GENES, LENGTH, STEPS = 60, 2, 6, 120
PC, PM = 0.8, 0.03


def express(chromosome):
    coordinates = []
    for start in range(0, GENES * LENGTH, LENGTH):
        value = 0
        for base in chromosome[start:start + LENGTH]:
            value = 4 * value + DNA.index(base)
        coordinates.append(-5 + 10 * value / (4 ** LENGTH - 1))
    return coordinates


def objective(chromosome):
    return sum(x * x for x in express(chromosome))


def optimize(seed=42):
    rng = random.Random(seed)
    population = ["".join(rng.choices(DNA, k=GENES * LENGTH))
                  for _ in range(POP)]
    best = min(population, key=objective)
    history = []
    for generation in range(STEPS + 1):
        candidate = min(population, key=objective)
        if objective(candidate) < objective(best):
            best = candidate
        if generation % 20 == 0:
            history.append((generation, objective(best)))
        if generation == STEPS:
            break
        next_population = [best]
        weights = [1 / (1 + objective(c)) for c in population]
        while len(next_population) < POP:
            a, b = rng.choices(population, weights=weights, k=2)
            child = a
            if rng.random() < PC:
                cut = rng.randrange(1, GENES * LENGTH)
                child = a[:cut] + b[cut:]
            child = "".join(rng.choice(DNA) if rng.random() < PM
                            else base for base in child)
            next_population.append(child)
        population = next_population
    return best, history


def main():
    best, history = optimize()
    print("USN:", USN)
    print("Gene Expression Algorithm")
    print("Minimize f(x, y) = x^2 + y^2 in [-5, 5]^2")
    print(f"Population={POP}, genes={GENES}, bases/gene={LENGTH}")
    print(f"Crossover={PC}, mutation/base={PM}, seed=42")
    for step, score in history:
        print(f"Generation {step:3d}: best fitness = {score:.10e}")
    print("Best chromosome:", best[:LENGTH], best[LENGTH:])
    print("Expressed position:",
          ", ".join(f"{x:.8f}" for x in express(best)))
    print(f"Minimum fitness: {objective(best):.10e}")


if __name__ == "__main__":
    main()

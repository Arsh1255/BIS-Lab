"""Minimize the sphere function using Levy flights and nest replacement."""
import math
import random

USN = "1BM24CS005"
N, DIM, STEPS = 30, 2, 200
LOW, HIGH, PA, SCALE = -5.0, 5.0, 0.25, 0.05


def fitness(x):
    return sum(v * v for v in x)


def levy(rng):
    beta = 1.5
    sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
             / (math.gamma((1 + beta) / 2) * beta
                * 2 ** ((beta - 1) / 2))) ** (1 / beta)
    return rng.gauss(0, sigma) / max(abs(rng.gauss(0, 1)),
                                    1e-12) ** (1 / beta)


def optimize(seed=42):
    rng = random.Random(seed)
    random_nest = lambda: [rng.uniform(LOW, HIGH)
                           for _ in range(DIM)]
    nests = [random_nest() for _ in range(N)]
    best = min(nests, key=fitness)[:]
    history = [(0, fitness(best))]
    for step in range(1, STEPS + 1):
        for _ in range(N):
            source = rng.choice(nests)
            proposal = [max(LOW, min(HIGH,
                source[d] + SCALE * levy(rng))) for d in range(DIM)]
            target = rng.randrange(N)
            if fitness(proposal) < fitness(nests[target]):
                nests[target] = proposal
        nests.sort(key=fitness)
        if fitness(nests[0]) < fitness(best):
            best = nests[0][:]
        # Replace the worst fraction; preserve the best solution.
        count = max(1, int(PA * N))
        nests[-count:] = [random_nest() for _ in range(count)]
        candidate = min(nests, key=fitness)
        if fitness(candidate) < fitness(best):
            best = candidate[:]
        if step % 40 == 0:
            history.append((step, fitness(best)))
    return best, history


def main():
    best, history = optimize()
    print("USN:", USN)
    print("Cuckoo Search")
    print("Minimize f(x, y) = x^2 + y^2 in [-5, 5]^2")
    print(f"Nests={N}, discovery={PA}, Levy beta=1.5, scale={SCALE}")
    print("Seed=42")
    for step, score in history:
        print(f"Iteration {step:3d}: best fitness = {score:.10e}")
    print("Best position:", ", ".join(f"{v:.8f}" for v in best))
    print(f"Minimum fitness: {fitness(best):.10e}")


if __name__ == "__main__":
    main()

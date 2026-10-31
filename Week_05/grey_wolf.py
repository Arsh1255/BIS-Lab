"""Minimize the sphere function using alpha, beta and delta wolves."""
import random

USN = "1BM24CS005"
N, DIM, STEPS = 30, 2, 100
LOW, HIGH = -5.0, 5.0


def fitness(x):
    return sum(v * v for v in x)


def optimize(seed=42):
    rng = random.Random(seed)
    wolves = [[rng.uniform(LOW, HIGH) for _ in range(DIM)]
              for _ in range(N)]
    best = min(wolves, key=fitness)[:]
    history = [(0, fitness(best))]
    for step in range(STEPS):
        leaders = sorted(wolves, key=fitness)[:3]
        a = 2 * (1 - step / (STEPS - 1))
        next_wolves = []
        for wolf in wolves:
            position = []
            for d in range(DIM):
                estimates = []
                for leader in leaders:
                    A = 2 * a * rng.random() - a
                    C = 2 * rng.random()
                    distance = abs(C * leader[d] - wolf[d])
                    estimates.append(leader[d] - A * distance)
                position.append(max(LOW, min(HIGH,
                                             sum(estimates) / 3)))
            next_wolves.append(position)
        wolves = next_wolves
        candidate = min(wolves, key=fitness)
        if fitness(candidate) < fitness(best):
            best = candidate[:]
        if (step + 1) % 20 == 0:
            history.append((step + 1, fitness(best)))
    return best, history


def main():
    best, history = optimize()
    print("USN:", USN)
    print("Grey Wolf Optimizer")
    print("Minimize f(x, y) = x^2 + y^2 in [-5, 5]^2")
    print(f"Wolves={N}, iterations={STEPS}, a decreases from 2 to 0")
    print("Seed=42")
    for step, score in history:
        print(f"Iteration {step:3d}: best fitness = {score:.10e}")
    print("Best position:", ", ".join(f"{v:.10f}" for v in best))
    print(f"Minimum fitness: {fitness(best):.10e}")


if __name__ == "__main__":
    main()

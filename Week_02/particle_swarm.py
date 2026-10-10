"""Minimize the two-dimensional sphere function using PSO."""
import random

USN = "1BM24CS005"
N, DIM, STEPS = 40, 2, 100
LOW, HIGH = -5.0, 5.0
W, C1, C2 = 0.7, 1.5, 1.5


def fitness(x):
    return sum(v * v for v in x)


def optimize(seed=42):
    rng = random.Random(seed)
    x = [[rng.uniform(LOW, HIGH) for _ in range(DIM)]
         for _ in range(N)]
    velocity = [[rng.uniform(-1, 1) for _ in range(DIM)]
                for _ in range(N)]
    personal = [p[:] for p in x]
    global_best = min(personal, key=fitness)[:]
    history = [(0, fitness(global_best))]
    for step in range(1, STEPS + 1):
        # All particles use the same global best for this iteration.
        guide = global_best[:]
        for i in range(N):
            for d in range(DIM):
                r1, r2 = rng.random(), rng.random()
                velocity[i][d] = (W * velocity[i][d]
                    + C1 * r1 * (personal[i][d] - x[i][d])
                    + C2 * r2 * (guide[d] - x[i][d]))
                x[i][d] = max(LOW, min(HIGH,
                                      x[i][d] + velocity[i][d]))
            if fitness(x[i]) < fitness(personal[i]):
                personal[i] = x[i][:]
        global_best = min(personal, key=fitness)[:]
        if step % 20 == 0:
            history.append((step, fitness(global_best)))
    return global_best, history


def main():
    best, history = optimize()
    print("USN:", USN)
    print("Particle Swarm Optimization")
    print("Minimize f(x, y) = x^2 + y^2 in [-5, 5]^2")
    print(f"Particles={N}, inertia={W}, c1={C1}, c2={C2}")
    print("Seed=42")
    for step, score in history:
        print(f"Iteration {step:3d}: best fitness = {score:.10e}")
    print("Best position:", ", ".join(f"{v:.10f}" for v in best))
    print(f"Minimum fitness: {fitness(best):.10e}")


if __name__ == "__main__":
    main()

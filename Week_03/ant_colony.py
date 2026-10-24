"""Find a short closed tour through five cities using ACO."""
import math
import random

USN = "1BM24CS005"
CITIES = [(0, 0), (2, 0), (2, 2), (0, 2), (1, 1)]
ANTS, STEPS = 25, 80
ALPHA, BETA, RHO, Q = 1.0, 3.0, 0.5, 10.0


def distances():
    return [[math.dist(a, b) for b in CITIES] for a in CITIES]


def tour_length(tour, distance):
    return sum(distance[a][b] for a, b in zip(tour, tour[1:]))


def optimize(seed=42):
    rng = random.Random(seed)
    n, distance = len(CITIES), distances()
    tau = [[1.0] * n for _ in range(n)]
    best, best_length, history = None, float("inf"), []
    for step in range(1, STEPS + 1):
        tours = []
        for _ in range(ANTS):
            tour = [rng.randrange(n)]
            unvisited = set(range(n)) - set(tour)
            while unvisited:
                current, choices = tour[-1], sorted(unvisited)
                weights = [tau[current][j] ** ALPHA
                           / distance[current][j] ** BETA
                           for j in choices]
                city = rng.choices(choices, weights=weights)[0]
                tour.append(city)
                unvisited.remove(city)
            tour.append(tour[0])
            length = tour_length(tour, distance)
            tours.append((tour, length))
            if length < best_length:
                best, best_length = tour[:], length
        tau = [[max(1e-12, (1 - RHO) * t) for t in row]
               for row in tau]
        for tour, length in tours:
            for a, b in zip(tour, tour[1:]):
                tau[a][b] += Q / length
                tau[b][a] += Q / length
        if step == 1 or step % 20 == 0:
            history.append((step, best_length))
    return best, best_length, history


def main():
    tour, length, history = optimize()
    print("USN:", USN)
    print("Ant Colony Optimization for TSP")
    print("Cities:", CITIES)
    print(f"Ants={ANTS}, alpha={ALPHA}, beta={BETA}, rho={RHO}")
    print("Seed=42")
    for step, score in history:
        print(f"Iteration {step:2d}: best length = {score:.6f}")
    print("Best closed tour:", " -> ".join(map(str, tour)))
    print(f"Tour length: {length:.6f}")


if __name__ == "__main__":
    main()

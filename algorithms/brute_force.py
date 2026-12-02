
from itertools import permutations
from time import perf_counter

from utils.distance import (
    calculate_distance_matrix,
    calculate_route_distance
)


def brute_force(distance_matrix):

    n = len(distance_matrix)

    # Prevent extremely expensive execution
    if n > 10:
        raise ValueError(
            "Brute Force supports a maximum of 10 cities."
        )

    start_time = perf_counter()

    best_route = None
    best_distance = float("inf")
    explored_routes = 0

    # Fix city 0 as the starting city
    cities = list(range(1, n))

    # Generate every possible permutation
    for permutation in permutations(cities):

        route = [0] + list(permutation) + [0]

        total_distance = calculate_route_distance(
            route, distance_matrix
        )

        explored_routes += 1

        # Update the best solution
        if total_distance < best_distance:
            best_distance = total_distance
            best_route = route

    end_time = perf_counter()

    return {
        "algorithm": "Brute Force",
        "route": best_route,
        "distance": float(best_distance),
        "execution_time": end_time - start_time,
        "explored_states": explored_routes,
        "optimal": True
    }


# Test the algorithm
if __name__ == "__main__":

    cities = [
        [0, 0],
        [3, 0],
        [3, 3],
        [6, 0]
    ]

    matrix = calculate_distance_matrix(cities)

    result = brute_force(matrix)

    print("Algorithm:", result["algorithm"])
    print("Best Route:", result["route"])
    print("Minimum Distance:", round(result["distance"], 2))

    print(
        "Execution Time:",
        round(result["execution_time"] * 1000, 4),
        "ms"
    )

    print("Explored Routes:", result["explored_states"])
    print("Optimal Solution:", result["optimal"])

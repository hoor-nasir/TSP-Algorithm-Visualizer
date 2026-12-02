
from functools import lru_cache
from time import perf_counter


def held_karp(distance_matrix):
    n = len(distance_matrix)
    start_time = perf_counter()

    explored_states = 0
    parent = {}

    @lru_cache(maxsize=None)
    def solve(current, remaining):
        nonlocal explored_states

        explored_states += 1

        if remaining == 0:
            return distance_matrix[current, 0]

        best_distance = float("inf")
        best_next = None

        for city in range(1, n):
            bit = 1 << city

            if remaining & bit:
                cost = (
                    distance_matrix[current, city]
                    + solve(city, remaining ^ bit)
                )

                if cost < best_distance:
                    best_distance = cost
                    best_next = city

        parent[(current, remaining)] = best_next

        return best_distance

    remaining = (1 << n) - 2
    best_distance = solve(0, remaining)

    route = [0]
    current = 0

    while remaining:
        next_city = parent[(current, remaining)]
        route.append(next_city)

        remaining ^= 1 << next_city
        current = next_city

    route.append(0)

    execution_time = perf_counter() - start_time

    solve.cache_clear()

    return {
        "algorithm": "Held-Karp",
        "route": route,
        "distance": float(best_distance),
        "execution_time": execution_time,
        "explored_states": explored_states,
        "optimal": True
    }

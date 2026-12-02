
from time import perf_counter
from functools import lru_cache

from algorithms.nearest_neighbor import nearest_neighbor


def branch_bound(distance_matrix):
    n = len(distance_matrix)
    start_time = perf_counter()

    initial = nearest_neighbor(distance_matrix)

    best_distance = initial["distance"]
    best_route = initial["route"]

    explored_states = 0
    pruned_states = 0

    @lru_cache(maxsize=None)
    def mst_cost(remaining):
        if len(remaining) <= 1:
            return 0.0

        visited = {remaining[0]}
        unvisited = set(remaining[1:])
        total = 0.0

        while unvisited:
            cost, next_city = min(
                (distance_matrix[a, b], b)
                for a in visited
                for b in unvisited
            )

            total += cost
            visited.add(next_city)
            unvisited.remove(next_city)

        return total

    def search(current, unvisited, route, cost):
        nonlocal best_distance, best_route
        nonlocal explored_states, pruned_states

        explored_states += 1

        if not unvisited:
            total = cost + distance_matrix[current, 0]

            if total < best_distance:
                best_distance = total
                best_route = route + [0]

            return

        lower_bound = (
            cost
            + min(
                distance_matrix[current, city]
                for city in unvisited
            )
            + mst_cost(tuple(sorted(unvisited)))
            + min(
                distance_matrix[city, 0]
                for city in unvisited
            )
        )

        if lower_bound >= best_distance:
            pruned_states += 1
            return

        ordered_cities = sorted(
            unvisited,
            key=lambda city: distance_matrix[current, city]
        )

        for city in ordered_cities:
            search(
                city,
                unvisited - {city},
                route + [city],
                cost + distance_matrix[current, city]
            )

    search(0, set(range(1, n)), [0], 0.0)

    execution_time = perf_counter() - start_time

    mst_cost.cache_clear()

    return {
        "algorithm": "Branch & Bound",
        "route": best_route,
        "distance": float(best_distance),
        "execution_time": execution_time,
        "explored_states": explored_states,
        "pruned_states": pruned_states,
        "optimal": True
    }

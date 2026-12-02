
from time import perf_counter
from utils.distance import calculate_route_distance


def nearest_neighbor(distance_matrix):
    n = len(distance_matrix)
    start_time = perf_counter()

    current_city = 0
    route = [0]
    unvisited = set(range(1, n))
    explored_states = 0

    while unvisited:
        nearest_city = None
        minimum_distance = float("inf")

        for city in unvisited:
            distance = distance_matrix[current_city, city]
            explored_states += 1

            if (
                nearest_city is None
                or (distance, city)
                < (minimum_distance, nearest_city)
            ):
                minimum_distance = distance
                nearest_city = city

        route.append(nearest_city)
        unvisited.remove(nearest_city)
        current_city = nearest_city

    route.append(0)

    total_distance = calculate_route_distance(
        route, distance_matrix
    )

    return {
        "algorithm": "Nearest Neighbor",
        "route": route,
        "distance": float(total_distance),
        "execution_time": perf_counter() - start_time,
        "explored_states": explored_states,
        "optimal": False
    }

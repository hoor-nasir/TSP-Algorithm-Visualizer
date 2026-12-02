
import numpy as np


def calculate_distance_matrix(cities):
    cities = np.asarray(cities, dtype=float)
    n = len(cities)

    distance_matrix = np.zeros((n, n), dtype=int)

    for i in range(n):
        for j in range(i + 1, n):

            distance = np.sqrt(
                (cities[i][0] - cities[j][0]) ** 2
                + (cities[i][1] - cities[j][1]) ** 2
            )

            distance = int(round(distance))

            distance_matrix[i][j] = distance
            distance_matrix[j][i] = distance

    return distance_matrix


def calculate_route_distance(route, distance_matrix):
    total_distance = 0

    for i in range(len(route) - 1):
        total_distance += int(
            distance_matrix[route[i], route[i + 1]]
        )

    return total_distance

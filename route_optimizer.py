import math
import itertools
import matplotlib.pyplot as plt

# Each delivery location is a point (x, y)
locations = {
    "Warehouse": (0, 0),
    "A": (2, 3),
    "B": (5, 4),
    "C": (1, 6),
    "D": (6, 1)
}

# Locations that can change order
delivery_points = ["A", "B", "C", "D"]

def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
def total_distance(route):
    total = 0
    for i in range(len(route) - 1):
        total += distance(locations[route[i]], locations[route[i + 1]])
    return total
route = ["Warehouse", "A", "B", "C", "D"]
print("Total distance:", total_distance(route))
def brute_force_best_route():
    best_route = None
    min_distance = float("inf")

    for perm in itertools.permutations(delivery_points):
        route = ["Warehouse"] + list(perm)
        dist = total_distance(route)

        if dist < min_distance:
            min_distance = dist
            best_route = route

    return best_route, min_distance
best_route, best_distance = brute_force_best_route()

print("Best route (brute force):", best_route)
print("Minimum distance:", best_distance)
def greedy_route():
    unvisited = delivery_points.copy()
    route = ["Warehouse"]
    current = "Warehouse"

    while unvisited:
        nearest = None
        nearest_distance = float("inf")

        for place in unvisited:
            d = distance(locations[current], locations[place])
            if d < nearest_distance:
                nearest_distance = d
                nearest = place

        route.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    return route, total_distance(route)
greedy_route_result, greedy_distance = greedy_route()

print("\nGreedy route:", greedy_route_result)
print("Greedy distance:", greedy_distance)
def plot_route(route, title):
    x = []
    y = []

    for place in route:
        x.append(locations[place][0])
        y.append(locations[place][1])

    plt.plot(x, y, marker='o')
    
    for place in route:
        plt.text(locations[place][0], locations[place][1], place)

    plt.title(title)
    plt.xlabel("X coordinate")
    plt.ylabel("Y coordinate")
    plt.grid(True)
    plt.show()
plot_route(best_route, "Brute Force Optimal Route")
plot_route(greedy_route_result, "Greedy Route")

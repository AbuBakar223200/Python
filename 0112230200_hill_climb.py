import random
import math

def parse_input():
    n = int(input("Enter the number of locations: "))
    print("Enter the coordinates of the locations (x y):")
    locations = [tuple(map(float, input().strip().split())) for _ in range(n)]
    return n, locations

def euclidean_distance(point1, point2):
    return math.sqrt((point2[0] - point1[0])**2 + (point2[1] - point1[1])**2)

def calculate_total_distance(route, locations):
    return sum(euclidean_distance(locations[route[i]], locations[route[i + 1]]) for i in range(len(route) - 1))

def generate_initial_solution(n):
    route = list(range(1, n))  
    random.shuffle(route)
    route = [0] + route + [0] 
    return route

def generate_neighbor(route):
    neighbor = route[:]
    i, j = random.sample(range(1, len(route) - 1), 2) 
    neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
    return neighbor

def hill_climbing(locations):
    current_route = generate_initial_solution(len(locations))
    current_distance = calculate_total_distance(current_route, locations)

    while True:
        neighbor = generate_neighbor(current_route)
        neighbor_distance = calculate_total_distance(neighbor, locations)

        if neighbor_distance < current_distance:
            current_route = neighbor
            current_distance = neighbor_distance
        else:
            break

    return current_route, current_distance

if __name__ == "__main__":
    n, locations = parse_input()

    hc_route, hc_distance = hill_climbing(locations)
    print("=== Hill Climbing Result ===")
    print(f"Route: {' -> '.join(map(str, [r + 1 for r in hc_route]))}")
    print(f"Total Distance: {hc_distance:.2f}")

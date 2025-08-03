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

def simulated_annealing(locations, initial_temperature=1000, cooling_rate=0.995, min_temperature=0.001, max_iterations=1000):
    current_route = generate_initial_solution(len(locations))
    current_distance = calculate_total_distance(current_route, locations)
    best_route = current_route[:]
    best_distance = current_distance

    temperature = initial_temperature
    iterations = 0

    while temperature > min_temperature and iterations < max_iterations:
        neighbor = generate_neighbor(current_route)
        neighbor_distance = calculate_total_distance(neighbor, locations)

        if neighbor_distance < current_distance or random.random() < math.exp((current_distance - neighbor_distance) / temperature):
            current_route = neighbor
            current_distance = neighbor_distance

            if current_distance < best_distance:
                best_route = current_route[:]
                best_distance = current_distance

        temperature *= cooling_rate
        iterations += 1

    return best_route, best_distance

if __name__ == "__main__":
    n, locations = parse_input()

    sa_route, sa_distance = simulated_annealing(locations)
    print("=== Simulated Annealing Result ===")
    print(f"Route: {' -> '.join(map(str, [r + 1 for r in sa_route]))}")
    print(f"Total Distance: {sa_distance:.2f}")

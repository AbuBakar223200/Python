import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen dimensions and grid size
GRID_SIZE = 30
MAP_WIDTH, MAP_HEIGHT = 15, 7
SCREEN_WIDTH, SCREEN_HEIGHT = MAP_WIDTH * GRID_SIZE, MAP_HEIGHT * GRID_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

# Create the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pac-Man AI")

# Clock to control frame rate
clock = pygame.time.Clock()

# Pac-Man's starting position
pacman_x, pacman_y = GRID_SIZE, GRID_SIZE
pacman_direction = "RIGHT"
pacman_speed = GRID_SIZE  # Speed per frame

# Map layout: 1 = Wall, 0 = Pathway, 2 = Pellet
map_layout = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 2, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

# Directions
DIRECTIONS = {
    "UP": (0, -1),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0),
}

# Function to draw the map
def draw_map():
    for row in range(len(map_layout)):
        for col in range(len(map_layout[row])):
            x = col * GRID_SIZE
            y = row * GRID_SIZE
            if map_layout[row][col] == 1:  # Wall
                pygame.draw.rect(screen, BLUE, (x, y, GRID_SIZE, GRID_SIZE))
            elif map_layout[row][col] == 2:  # Pellet
                pygame.draw.circle(screen, GREEN, (x + GRID_SIZE // 2, y + GRID_SIZE // 2), 5)

# Function to draw Pac-Man
def draw_pacman(x, y):
    pygame.draw.circle(screen, YELLOW, (x + GRID_SIZE // 2, y + GRID_SIZE // 2), GRID_SIZE // 2 - 2)

# Move Pac-Man
def move_pacman():
    global pacman_x, pacman_y, pacman_direction

    # Calculate the next position
    dx, dy = DIRECTIONS[pacman_direction]
    new_x, new_y = pacman_x + dx * pacman_speed, pacman_y + dy * pacman_speed

    # Check if the next position is a wall
    if not is_wall(new_x, new_y):
        pacman_x, pacman_y = new_x, new_y

    # Check if there's a pellet to eat
    eat_pellet(pacman_x, pacman_y)

# Check if a position is a wall
def is_wall(x, y):
    col = x // GRID_SIZE
    row = y // GRID_SIZE
    if 0 <= row < len(map_layout) and 0 <= col < len(map_layout[row]):
        return map_layout[row][col] == 1
    return True

# Eat pellet
def eat_pellet(x, y):
    col = x // GRID_SIZE
    row = y // GRID_SIZE
    if map_layout[row][col] == 2:
        map_layout[row][col] = 0  # Remove pellet

# AI logic to decide Pac-Man's direction
def decide_direction():
    global pacman_direction

    # Find the closest pellet
    pellet = find_nearest_pellet()
    if pellet:
        path = find_path_to_pellet(pellet)

        if path:
            # Set Pac-Man's direction towards the next step in the path
            next_step = path[1]
            if next_step[0] < pacman_x:
                pacman_direction = "LEFT"
            elif next_step[0] > pacman_x:
                pacman_direction = "RIGHT"
            elif next_step[1] < pacman_y:
                pacman_direction = "UP"
            elif next_step[1] > pacman_y:
                pacman_direction = "DOWN"

# Find the nearest pellet
def find_nearest_pellet():
    closest_pellet = None
    min_distance = float('inf')

    for row in range(len(map_layout)):
        for col in range(len(map_layout[row])):
            if map_layout[row][col] == 2:  # Pellet
                distance = abs(pacman_x // GRID_SIZE - col) + abs(pacman_y // GRID_SIZE - row)
                if distance < min_distance:
                    min_distance = distance
                    closest_pellet = (row, col)
    return closest_pellet

# Find the shortest path to the nearest pellet using BFS
def find_path_to_pellet(pellet):
    start = (pacman_y // GRID_SIZE, pacman_x // GRID_SIZE)  # Starting position (row, col)
    goal = pellet  # Target pellet position (row, col)

    # BFS to find the path
    queue = [(start, [])]
    visited = set()

    while queue:
        (current_row, current_col), path = queue.pop(0)

        if (current_row, current_col) == goal:
            return path + [(current_row, current_col)]

        for direction, (dx, dy) in DIRECTIONS.items():
            next_row, next_col = current_row + dy, current_col + dx

            if 0 <= next_row < len(map_layout) and 0 <= next_col < len(map_layout[0]):
                if (next_row, next_col) not in visited and not is_wall(next_col * GRID_SIZE, next_row * GRID_SIZE):
                    visited.add((next_row, next_col))
                    queue.append(((next_row, next_col), path + [(current_row, current_col)]))
    return None

# Main game loop
def main():
    global pacman_x, pacman_y
    running = True
    while running:
        screen.fill(BLACK)
        draw_map()
        draw_pacman(pacman_x, pacman_y)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Decide Pac-Man's next direction and move
        decide_direction()
        move_pacman()

        pygame.display.flip()
        clock.tick(10)  # Control the game speed

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

import heapq

def a_star(maze, start, end):
    rows, cols = len(maze), len(maze[0])
    start_x, start_y = start
    end_x, end_y = end

    def heuristic(x, y):
        return abs(x - end_x) + abs(y - end_y)

    open_set = []
    heapq.heappush(open_set, (0, start))  

    g_costs = {start: 0}
    came_from = {}

    while open_set:
        
        _, current = heapq.heappop(open_set)
        current_x, current_y = current

        
        if current == end:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1] 
       
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            neighbor = (current_x + dx, current_y + dy)

            
            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols and maze[neighbor[0]][neighbor[1]] == 0:
                new_g_cost = g_costs[current] + 1

                
                if neighbor not in g_costs or new_g_cost < g_costs[neighbor]:
                    g_costs[neighbor] = new_g_cost
                    priority = new_g_cost + heuristic(neighbor[0], neighbor[1])
                    heapq.heappush(open_set, (priority, neighbor))
                    came_from[neighbor] = current

    
    return None


rows = int(input("Enter the number of row: "))
cols = int(input("Enter the number of column: "))

print("Enter the value by row:")
maze = []
for i in range(rows):
    row = list(map(int, input().split()))
    maze.append(row)


start_x, start_y = map(int, input("Enter start position(x y): ").split())
end_x, end_y = map(int, input("Enter destination position(x y): ").split())


path = a_star(maze, (start_x, start_y), (end_x, end_y))
if path:
    print("Path found:", path)
else:
    print("No path")

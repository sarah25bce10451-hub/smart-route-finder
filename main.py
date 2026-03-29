import heapq

def a_star(graph, start, goal, heuristic):
    open_list = []
    heapq.heappush(open_list, (0, start))
    
    came_from = {}
    cost_so_far = {start: 0}
    
    while open_list:
        current_cost, current = heapq.heappop(open_list)
        
        if current == goal:
            break
        
        for neighbor, cost in graph[current]:
            new_cost = cost_so_far[current] + cost
            
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + heuristic[neighbor]
                heapq.heappush(open_list, (priority, neighbor))
                came_from[neighbor] = current
    
    # Reconstruct path
    path = []
    node = goal
    
    while node != start:
        path.append(node)
        node = came_from[node]
    
    path.append(start)
    path.reverse()
    
    return path, cost_so_far[goal]

# Sample Graph (Cities)
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 1)],
    'E': [('G', 2)],
    'F': [('G', 2)],
    'G': []
}
# Heuristic values (estimated distance to goal)
heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 1,
    'E': 1,
    'F': 2,
    'G': 0
}
start = input("Enter start node: ")
goal = input("Enter goal node: ")
path, cost = a_star(graph, start, goal, heuristic)

print("\nShortest Path:", path)
print("Total Cost:", cost)
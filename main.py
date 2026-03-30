import heapq
import networkx as nx
import matplotlib.pyplot as plt

# 🔹 A* Algorithm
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
    
    # 🔹 Reconstruct path
    path = []
    node = goal
    
    while node != start:
        path.append(node)
        node = came_from[node]
    
    path.append(start)
    path.reverse()
    
    return path, cost_so_far[goal]


# 🔹 Graph Visualization
def draw_graph(graph, path):
    G = nx.DiGraph()
    
    # Add edges
    for node in graph:
        for neighbor, cost in graph[node]:
            G.add_edge(node, neighbor, weight=cost)
    
    pos = nx.spring_layout(G)
    
    # Draw nodes & edges
    nx.draw(G, pos, with_labels=True, node_size=2000)
    
    # Highlight shortest path
    path_edges = list(zip(path, path[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=3)
    
    # Show weights
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    
    plt.title("A* Shortest Path Visualization")
    plt.show()
# 🔹 Sample Graph
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 1)],
    'E': [('G', 2)],
    'F': [('G', 2)],
    'G': []
}
# 🔹 Heuristic Values
heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 1,
    'E': 1,
    'F': 2,
    'G': 0
}
# 🔹 User Input
start = input("Enter start node: ").upper()
goal = input("Enter goal node: ").upper()

# 🔹 Run Algorithm
path, cost = a_star(graph, start, goal, heuristic)

# 🔹 Output
print("\nShortest Path:", path)
print("Total Cost:", cost)

# 🔹 Draw Graph
draw_graph(graph, path)

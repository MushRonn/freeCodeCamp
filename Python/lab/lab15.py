# Implement the Depth-First Search Algorithm

def dfs(adjacency_metrix, start_node):
    stack = [start_node]
    visited = []
    
    while stack:
        current = stack.pop()
        
        if current not in visited:
            visited.append(current)
            
            for neighbor in range(len(adjacency_metrix[current])):
                if adjacency_metrix[current][neighbor] == 1 and neighbor not in visited:
                    stack.append(neighbor)
                    
    return visited
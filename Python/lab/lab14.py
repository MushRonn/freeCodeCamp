# Build an Adjacency List to Matrix Converter

def adjacency_list_to_matrix(adjacency_list):
    number_of_nodes = len(adjacency_list)
    matrix = [[0] * number_of_nodes for _ in range(number_of_nodes)]
    
    for node, neighbors in adjacency_list.items():
        for neighbor in neighbors:
            matrix[node][neighbor] = 1
            
    for row in matrix:
        print(row)
        
    return matrix
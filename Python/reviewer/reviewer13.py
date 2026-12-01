# GRAPHS, TREES, PRIORITY QUEUES, AND HEAPS REVIEW
# ================================================
#
# GRAPHS OVERVIEW
# ---------------
# A graph is a collection of nodes (vertices) connected by edges. Nodes may
# represent places, people, computers, tasks, or other items; edges represent
# their connections. Graphs are used for maps, networks, recommendations, and
# dependency resolution.
#
# Common graph types:
# - Directed: edges have a direction, from one node to another.
# - Undirected: edges have no direction; a connection works both ways.
# - Vertex: a node, often identified by a label or number.
# - Cyclic: contains a path that starts and ends at the same node.
# - Acyclic: contains no cycles. A directed acyclic graph is called a DAG.
# - Edge-labeled: edges have labels describing the connection.
# - Weighted: edges have numeric weights, such as cost or distance.
# - Disconnected: has at least two nodes that are not connected by a path.
#
# GRAPH TRAVERSALS
# -----------------
# Traversal means visiting nodes in a graph.
#
# Breadth-First Search (BFS):
# - Uses a queue, usually FIFO (First In, First Out).
# - Explores the graph level by level, visiting nearby nodes first.
# - Finds a shortest path in an unweighted graph.
#
# Depth-First Search (DFS):
# - Uses a stack, usually LIFO (Last In, First Out), or recursion.
# - Follows one branch as far as possible before backtracking.
# - Useful for path finding, cycle detection, and exploring connected nodes.
#
# GRAPH REPRESENTATIONS
# ---------------------
# Adjacency list:
# - Stores a list of neighbors for each node.
# - Space efficient for sparse graphs (graphs with relatively few edges).
# - Convenient for iterating over a node's neighbors.
#
# Example:
# graph = {
#     0: [1, 2],
#     1: [0],
#     2: [0]
# }
#
# Adjacency matrix:
# - A 2D array where rows and columns represent nodes.
# - A cell indicates whether an edge exists (or stores its weight).
# - Uses more space for large, sparse graphs.
# - Allows fast checking for an edge between two nodes.
#
# Example for the graph above:
# matrix = [
#     [0, 1, 1],
#     [1, 0, 0],
#     [1, 0, 0]
# ]
#
# TREES
# -----
# A tree is a connected, acyclic graph. There is a path between every pair of
# nodes, and there are no cycles.
#
# Common tree types:
#
# Binary tree:
# - Each node has at most two children: a left child and a right child.
#
# Binary Search Tree (BST):
# - A binary tree organized by value.
# - Values in a node's left subtree are less than the node's value.
# - Values in a node's right subtree are greater than the node's value.
#
# Trie (prefix tree):
# - Stores strings as paths of characters.
# - Shared prefixes are stored once.
# - Useful for autocomplete, prefix searches, and spell checking.
# - Search and insertion take O(L) time, where L is the string length.
#
# PRIORITY QUEUES
# ---------------
# A priority queue is an abstract data type where each item has a priority.
# Items are served by priority rather than just insertion order.
#
# Compare:
# - Ordinary queue: FIFO; the first item added is removed first.
# - Stack: LIFO; the most recently added item is removed first.
# - Priority queue: the item with the highest priority is served first.
#
# In Python's heapq module, the smallest numeric priority comes out first.
# A smaller number can therefore represent a higher priority.
#
# HEAPS
# -----
# A heap is a specialized tree-based structure that follows a heap property.
#
# Max-heap:
# - Each parent is greater than or equal to its children.
# - The largest element is at the root.
#
# Min-heap:
# - Each parent is less than or equal to its children.
# - The smallest element is at the root.
#
# Python's heapq module implements a min-heap using a regular list:
#
# import heapq
#
# my_heap = []
# heapq.heappush(my_heap, 9)
# heapq.heappush(my_heap, 3)
# heapq.heappush(my_heap, 5)
# print(my_heap)  # [3, 9, 5] (heap order, not fully sorted order)
#
# smallest = heapq.heappop(my_heap)  # 3; removes and returns the minimum
# print(my_heap)                     # [5, 9]
#
# # Push a value, then pop and return the smallest value in one operation.
# smallest = heapq.heappushpop(my_heap, 7)  # 5
# print(my_heap)                            # [7, 9]
#
# # Convert an existing list into a heap in place.
# nums = [5, 7, 3, 1]
# heapq.heapify(nums)
#
# PRIORITIES WITH TUPLES
# ----------------------
# Tuples can pair a priority with an item. heapq compares the first tuple
# element first, so the smallest priority is removed first:
#
# my_heap = []
# heapq.heappush(my_heap, (3, 'A'))
# heapq.heappush(my_heap, (2, 'B'))
# heapq.heappush(my_heap, (1, 'C'))
# print(heapq.heappop(my_heap))  # (1, 'C')
#
# QUICK REVIEW
# ------------
# - Graphs model nodes and the connections between them.
# - BFS uses a queue and explores level by level; DFS uses a stack or recursion
#   and explores a branch before backtracking.
# - Adjacency lists suit sparse graphs; adjacency matrices make edge checks
#   direct but can use substantial space.
# - A tree is connected and acyclic; a DAG is directed and acyclic.
# - Tries store shared string prefixes and support operations in O(L) time.
# - Priority queues serve by priority, rather than insertion order alone.
# - heapq is a min-heap: heappop returns the smallest item.

# My score is 19 out of 20
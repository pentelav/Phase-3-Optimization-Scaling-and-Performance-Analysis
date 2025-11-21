# Representing a graph by the adjacency list Implements a LargeGraph class. 
# It has two functions namely Breadth-First Search (BFS) traversal and Shortest Path computation of two nodes. 
# The graph is generated dynamically where the number of nodes 1000 is used as random edges to generate a large dataset. 
# BFS method looks into all the networking nodes that interrelate to the starting node whereas the shortest path method locates the shortest path between two nodes by utilizing the BFS.

import random
from collections import deque, defaultdict

class LargeGraph:
    def __init__(self, num_nodes):
        # Initializing the graph with an adjacency list using defaultdict to store connections
        self.num_nodes = num_nodes
        self.graph = defaultdict(list)  # Using defaultdict for the adjacency list

    def add_edge(self, u, v):
        # Adding an undirected edge between nodes u and v by updating the adjacency list
        self.graph[u].append(v)
        self.graph[v].append(u)

    def bfs(self, start):
        # Performing Breadth-First Search (BFS) starting from the given node
        visited = [False] * self.num_nodes  # Marking all nodes as unvisited initially
        queue = deque([start])  # Initializing the queue with the start node
        visited[start] = True  # Marking the start node as visited
        traversal_order = []  # List to store the order of visited nodes

        while queue:
            # Dequeuing a node from the front of the queue for exploration
            node = queue.popleft()
            traversal_order.append(node)  # Appending the node to the traversal order

            for neighbor in self.graph[node]:
                # Visiting all neighbors of the current node
                if not visited[neighbor]:
                    visited[neighbor] = True  # Marking the neighbor as visited
                    queue.append(neighbor)  # Enqueuing the neighbor for future exploration
        return traversal_order  # Returning the order of visited nodes

    def shortest_path(self, start, end):
        # Finding the shortest path from start to end using BFS
        visited = [False] * self.num_nodes  # Marking all nodes as unvisited initially
        parent = [-1] * self.num_nodes  # Array to store the parent of each node
        queue = deque([start])  # Initializing the queue with the start node
        visited[start] = True  # Marking the start node as visited

        while queue:
            # Dequeuing a node for exploration
            node = queue.popleft()

            for neighbor in self.graph[node]:
                # Visiting each neighbor of the current node
                if not visited[neighbor]:
                    visited[neighbor] = True  # Marking the neighbor as visited
                    parent[neighbor] = node  # Storing the current node as the parent of the neighbor
                    queue.append(neighbor)  # Enqueuing the neighbor for further exploration

                    # Exiting early if the end node is found
                    if neighbor == end:
                        path = []  # List to store the shortest path
                        while neighbor != -1:
                            path.append(neighbor)  # Appending each node in the path
                            neighbor = parent[neighbor]  # Traversing back to the start node
                        return path[::-1]  # Reversing the path to get start -> end order
        return None  # Returning None if no path exists between start and end

# Example usage

# Initializing a large graph with 1000 nodes
graph = LargeGraph(1000)

# Adding random edges to simulate a large graph 
for _ in range(5000):
    u = random.randint(0, 999)
    v = random.randint(0, 999)
    if u != v:
        graph.add_edge(u, v)

# Performing BFS starting from node 0
bfs_order = graph.bfs(0)
print(f"BFS Traversal starting from node 0: {bfs_order[:10]}...")  # Displaying the first 10 nodes visited

# Finding the shortest path from node 0 to node 999
shortest_path = graph.shortest_path(0, 999)
print(f"Shortest path from node 0 to node 999: {shortest_path}")

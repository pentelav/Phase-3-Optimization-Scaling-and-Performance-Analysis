# Implementation of a Graph data type and a Breadth-First Search (BFS) on a 10,000 node graph. 
# It also has a stress test of BFS algorithm which involves time taken by BFS algorithm on large graph. 
# The graph is built in the form of a circle with every node having connections to the other node and the final node having connection to the initial node forming a circle.

import time
from collections import deque

class Graph:
    def __init__(self, vertices):
        # Initializing the graph with a given number of vertices and adjacency list
        self.V = vertices
        self.adj = [[] for _ in range(vertices)]  # Creating an adjacency list for each vertex

    def add_edge(self, u, v):
        # Adding an edge from vertex u to vertex v
        self.adj[u].append(v)  # Appending the neighbor v to the adjacency list of u

    def bfs(self, start):
        # Performing BFS starting from the given node
        visited = [False] * self.V  # Marking all nodes as unvisited initially
        queue = deque([start])  # Enqueuing the start node
        visited[start] = True  # Marking the start node as visited

        while queue:
            # Dequeuing a node and exploring its neighbors
            node = queue.popleft()
            for neighbor in self.adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True  # Marking the neighbor as visited
                    queue.append(neighbor)  # Enqueuing the neighbor for future exploration

# Stress test for BFS
def stress_test_bfs(graph):
    # Measuring the time taken to perform BFS on the graph
    start = time.time()
    graph.bfs(0)  # Starting BFS traversal from node 0
    end = time.time()
    print(f"BFS completed in {end - start} seconds")  # Printing the time taken for BFS

# Creating a large graph with 10,000 nodes
g = Graph(10000)
for i in range(10000):
    # Adding edges to create a circular graph where each node points to the next
    g.add_edge(i, (i + 1) % 10000)  # Making the graph circular

# Running the stress test to measure BFS performance
stress_test_bfs(g)

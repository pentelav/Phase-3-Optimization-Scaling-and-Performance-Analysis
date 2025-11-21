# Adjacency matrix is used to implement a Graph data structure to represent edges of the vertices. 
# It offers the means to add the edges, search the neighbors, and Breadth-First Search (BFS) traversal.

# Optimizing Graph using Adjacency Matrix for dense graphs
class Graph:
    def __init__(self, num_vertices, directed=False):
        # Initializing the graph with an adjacency matrix for the given number of vertices
        self.graph = [[0] * num_vertices for _ in range(num_vertices)]  # Creating an adjacency matrix
        self.directed = directed  # Storing whether the graph is directed or undirected
        self.num_vertices = num_vertices  # Storing the number of vertices

    def add_edge(self, u, v, weight=1):
        # Adding an edge between vertices u and v with the specified weight
        self.graph[u][v] = weight  # Setting the weight for the edge from u to v
        if not self.directed:
            # Ensuring the graph is undirected by adding the reverse edge
            self.graph[v][u] = weight  # Setting the weight for the edge from v to u

    def get_neighbors(self, u):
        # Retrieving the neighbors of vertex u by checking the adjacency matrix
        return [v for v in range(self.num_vertices) if self.graph[u][v] != 0]  # Returning all vertices connected to u

    def bfs(self, start):
        # Performing Breadth-First Search (BFS) starting from the given node
        visited = [False] * self.num_vertices  # Marking all nodes as unvisited initially
        queue = [start]  # Initializing the queue with the starting node
        visited[start] = True  # Marking the starting node as visited
        order = []  # List to store the order of visited nodes

        while queue:
            # Visiting nodes level by level
            node = queue.pop(0)  # Dequeuing the first node from the queue
            order.append(node)  # Adding the node to the order list

            for neighbor in self.get_neighbors(node):
                # Exploring neighbors of the current node
                if not visited[neighbor]:
                    visited[neighbor] = True  # Marking the neighbor as visited
                    queue.append(neighbor)  # Enqueuing the neighbor for future exploration
        return order  # Returning the order of visited nodes

# Example usage
g = Graph(5)  # Creating a graph with 5 vertices
g.add_edge(0, 1)  # Adding an edge between node 0 and node 1
g.add_edge(1, 2)  # Adding an edge between node 1 and node 2
g.add_edge(3, 4)  # Adding an edge between node 3 and node 4
print(g.bfs(0))  # Performing BFS traversal starting from node 0

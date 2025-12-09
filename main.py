import time

class Graph:
    def __init__(self):
        # Initialize the graph with empty lists for vertices, edges, and adjacency list
        self.vertices = [] 
        self.edges = []  
        self.adjacency_list = {}  

    def addEdge(self, u, v, weight):  
        # Add the edge to the list of edges
        self.edges.append((u, v, weight)) 
        
        # If the vertices are not already in the list of vertices, add them and initialize their adjacency list
        if u not in self.vertices:
            self.vertices.append(u)
            self.adjacency_list[u] = []

        if v not in self.vertices:
            self.vertices.append(v) 
            self.adjacency_list[v] = [] 

        # Add the edge to the adjacency lists of both vertices
        self.adjacency_list[u].append((v, weight))  
        self.adjacency_list[v].append((u, weight))
  
    def find_parent(self, parent, i):  
        # Find the parent of the vertex i using recursion
        if parent[i] == i:  
            return i  
        return self.find_parent(parent, parent[i])  
  
    def union(self, parent, rank, x, y):  
        # Union operation to merge two sets by rank
        root_x = self.find_parent(parent, x)  
        root_y = self.find_parent(parent, y)  
        if rank[root_x] < rank[root_y]:  
            parent[root_x] = root_y  
        elif rank[root_x] > rank[root_y]:  
            parent[root_y] = root_x  
        else:  
            parent[root_y] = root_x  
            rank[root_x] += 1  
  
    def kruskal(self):  
        # Kruskal's algorithm to find the Minimum Spanning Tree (MST)
        minimum_spanning_tree = []  
        parent = {}  
        rank = {}  

        # Initialize parent and rank for each vertex
        for v in self.vertices:  
            parent[v] = v  
            rank[v] = 0  

        cost = 0
        # Sort the edges based on their weights
        sorted_edges = sorted(self.edges, key=lambda x: x[2])  

        # Iterate through sorted edges
        for edge in sorted_edges:  
            u, v, weight = edge  
            root_u = self.find_parent(parent, u)  
            root_v = self.find_parent(parent, v)  

            # If including this edge doesn't cause a cycle, add it to the minimum spanning tree
            if root_u != root_v:  
                minimum_spanning_tree.append(edge)  
                self.union(parent, rank, root_u, root_v) 
                cost += weight 

        return minimum_spanning_tree, cost
    
    def prim(self):
        # Prim's algorithm to find the Minimum Spanning Tree (MST)
        vt = [self.vertices[0]] # Set of tree vertices initialized with an arbitrary vertex
        et = [] # Edges in the minimum spanning tree
        length = len(self.vertices)
        cost = 0

        # Iterate until all vertices are added to the minimum spanning tree
        for i in range(length - 1):
            edge = self.findMinimumEdge(vt)
            vt.append(edge[1])
            et.append(edge)
            cost += edge[2]
        
        return et, cost
    
    def findMinimumEdge(self, vt):
        # Find the minimum edge connecting a vertex in the minimum spanning tree to a vertex not in the tree
        edges = [edge for x in self.edges for edge in self.makeBidirectional(x) if edge[0] in vt if edge[1] in set(set(self.vertices) - set(vt))]
        edges.sort(key = lambda x : x[2])
        return edges[0]
    
    def makeBidirectional(self, edge):
        # Make an edge bidirectional
        return [(edge[0], edge[1], edge[2]), (edge[1], edge[0], edge[2])]

# Create a Graph object
g = Graph()

# Read the edges from the file and add them to the graph
with open("cleaned_data.csv", "r") as file:
    file.readline()  # Skip the header
    edges = file.readlines()
    for edge in edges:
        edge = edge.split(",")
        source, destination, weight = edge
        # Add the edge to the graph
        g.addEdge(eval(source), eval(destination), eval(weight))

# Function to calculate the execution time of Prims's algorithm
def time_prim(graph):
    start_time = time.time()
    mst_prim , cost_prim = graph.prim()
    end_time = time.time()
    execution_time = end_time - start_time
    return execution_time, mst_prim, cost_prim

# Function to calculate the execution time of Kruskal's algorithm
def time_kruskal(graph):
    start_time = time.time()
    mst_kruskal, cost_kruskal = graph.kruskal()
    end_time = time.time()
    execution_time = end_time - start_time
    return execution_time, mst_kruskal, cost_kruskal

# Find the Minimum Spanning Tree using Prim's algorithm
execution_prim, mst_prim, cost_prim = time_prim(g)

# Find the Minimum Spanning Tree using Kruskal's algorithm
execution_kruskal, mst_kruskal, cost_kruskal = time_kruskal(g)


# Print execution time
print(f"Execution time for Prim: {execution_prim:.3f} seconds")
print(f"Execution time for Kruskal: {execution_kruskal:.3f} seconds")

# Print the costs and MSTs
print("\n\n")
print(f"Cost for Prim: {cost_prim:.2f}")
print(f"Cost for Kruskal: {cost_kruskal:.2f}")
print("\n\n")

print("=================================================================")
print(f"Prim MST:\n\n{mst_prim}")
print("\n\n")

print("=================================================================")
print(f"Kruskal MST:\n\n{mst_kruskal}")

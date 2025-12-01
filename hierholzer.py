"""
Hierholzer's Algorithm - Eulerian Path/Circuit
An Eulerian path visits every edge exactly once.
An Eulerian circuit is an Eulerian path that starts and ends at the same vertex.
"""

from collections import defaultdict, deque


class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)
        self.in_degree = [0] * vertices
        self.out_degree = [0] * vertices
    
    def add_edge(self, u, v):
        """Add a directed edge from u to v"""
        self.graph[u].append(v)
        self.out_degree[u] += 1
        self.in_degree[v] += 1
    
    def has_eulerian_path(self):
        """Check if graph has an Eulerian path"""
        start_vertices = 0
        end_vertices = 0
        
        for i in range(self.V):
            if self.out_degree[i] - self.in_degree[i] == 1:
                start_vertices += 1
            elif self.in_degree[i] - self.out_degree[i] == 1:
                end_vertices += 1
            elif self.in_degree[i] != self.out_degree[i]:
                return False
        
        # Eulerian circuit: all vertices have equal in/out degree
        # Eulerian path: exactly one vertex has out_degree - in_degree = 1
        #                and one vertex has in_degree - out_degree = 1
        return (start_vertices == 0 and end_vertices == 0) or \
               (start_vertices == 1 and end_vertices == 1)
    
    def find_start_vertex(self):
        """Find the starting vertex for Eulerian path"""
        for i in range(self.V):
            if self.out_degree[i] - self.in_degree[i] == 1:
                return i
            if self.out_degree[i] > 0:
                # If no specific start vertex, use any vertex with outgoing edges
                start = i
        return start
    
    def hierholzer(self):
        """
        Find Eulerian path using Hierholzer's algorithm
        Returns the path as a list of vertices
        """
        if not self.has_eulerian_path():
            return None
        
        # Find starting vertex
        start = self.find_start_vertex()
        
        # Create a copy of the graph for traversal
        graph_copy = defaultdict(list)
        for u in self.graph:
            graph_copy[u] = self.graph[u][:]
        
        # Stack for DFS and path for result
        stack = [start]
        path = []
        
        current = start
        while stack:
            if graph_copy[current]:
                # If current vertex has unvisited edges
                next_vertex = graph_copy[current].pop()
                stack.append(next_vertex)
                current = next_vertex
            else:
                # If no more edges, add to path and backtrack
                path.append(current)
                current = stack.pop()
        
        # Reverse to get correct order
        return path[::-1]


# Example usage
if __name__ == "__main__":
    print("=== Hierholzer's Algorithm - Eulerian Path ===\n")
    
    # Example 1: Eulerian circuit
    print("Example 1: Eulerian Circuit")
    g1 = Graph(4)
    g1.add_edge(0, 1)
    g1.add_edge(1, 2)
    g1.add_edge(2, 3)
    g1.add_edge(3, 0)
    
    path1 = g1.hierholzer()
    if path1:
        print(f"Eulerian path found: {' -> '.join(map(str, path1))}")
    else:
        print("No Eulerian path exists")
    
    print("\n" + "="*50 + "\n")
    
    # Example 2: Eulerian path (not circuit)
    print("Example 2: Eulerian Path")
    g2 = Graph(5)
    g2.add_edge(0, 1)
    g2.add_edge(1, 2)
    g2.add_edge(2, 3)
    g2.add_edge(3, 4)
    g2.add_edge(4, 2)
    g2.add_edge(2, 0)
    
    path2 = g2.hierholzer()
    if path2:
        print(f"Eulerian path found: {' -> '.join(map(str, path2))}")
    else:
        print("No Eulerian path exists")
    
    print("\n" + "="*50 + "\n")
    
    # Example 3: No Eulerian path
    print("Example 3: No Eulerian Path")
    g3 = Graph(3)
    g3.add_edge(0, 1)
    g3.add_edge(1, 2)
    
    path3 = g3.hierholzer()
    if path3:
        print(f"Eulerian path found: {' -> '.join(map(str, path3))}")
    else:
        print("No Eulerian path exists")


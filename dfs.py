"""
DFS - Depth-First Search
Explores as far as possible along each branch before backtracking.
Time Complexity: O(V + E) where V is vertices and E is edges
"""

from collections import defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)
    
    def add_edge(self, u, v):
        """Add an edge from u to v"""
        self.graph[u].append(v)
    
    def dfs_recursive(self, start, visited=None):
        """
        DFS using recursion
        Returns list of visited vertices in DFS order
        """
        if visited is None:
            visited = set()
        
        visited.add(start)
        result = [start]
        
        for neighbor in self.graph[start]:
            if neighbor not in visited:
                result.extend(self.dfs_recursive(neighbor, visited))
        
        return result
    
    def dfs_iterative(self, start):
        """
        DFS using iteration (stack)
        Returns list of visited vertices in DFS order
        """
        visited = set()
        stack = [start]
        result = []
        
        while stack:
            vertex = stack.pop()
            
            if vertex not in visited:
                visited.add(vertex)
                result.append(vertex)
                
                # Add neighbors in reverse order to maintain left-to-right traversal
                for neighbor in reversed(self.graph[vertex]):
                    if neighbor not in visited:
                        stack.append(neighbor)
        
        return result
    
    def dfs_all_components(self):
        """
        Perform DFS on all components of the graph
        Returns list of all vertices visited
        """
        visited = set()
        result = []
        
        # Get all vertices
        all_vertices = set(self.graph.keys())
        for neighbors in self.graph.values():
            all_vertices.update(neighbors)
        
        for vertex in all_vertices:
            if vertex not in visited:
                component = self.dfs_recursive(vertex, visited)
                result.extend(component)
        
        return result
    
    def has_path(self, start, end):
        """Check if there's a path from start to end using DFS"""
        visited = set()
        stack = [start]
        
        while stack:
            vertex = stack.pop()
            
            if vertex == end:
                return True
            
            if vertex not in visited:
                visited.add(vertex)
                for neighbor in self.graph[vertex]:
                    if neighbor not in visited:
                        stack.append(neighbor)
        
        return False
    
    def find_path(self, start, end):
        """Find a path from start to end using DFS"""
        visited = set()
        stack = [(start, [start])]
        
        while stack:
            vertex, path = stack.pop()
            
            if vertex == end:
                return path
            
            if vertex not in visited:
                visited.add(vertex)
                for neighbor in self.graph[vertex]:
                    if neighbor not in visited:
                        stack.append((neighbor, path + [neighbor]))
        
        return None


# Example usage
if __name__ == "__main__":
    print("=== DFS - Depth-First Search ===\n")
    
    # Create a directed graph
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)
    g.add_edge(1, 4)
    g.add_edge(2, 5)
    g.add_edge(2, 6)
    g.add_edge(4, 7)
    
    print("Graph edges:")
    for vertex, neighbors in sorted(g.graph.items()):
        print(f"  {vertex} -> {neighbors}")
    
    print("\n" + "="*50 + "\n")
    
    # DFS Recursive
    print("DFS Recursive starting from vertex 0:")
    dfs_rec = g.dfs_recursive(0)
    print(f"  Visited order: {' -> '.join(map(str, dfs_rec))}")
    
    print("\n" + "="*50 + "\n")
    
    # DFS Iterative
    print("DFS Iterative starting from vertex 0:")
    dfs_iter = g.dfs_iterative(0)
    print(f"  Visited order: {' -> '.join(map(str, dfs_iter))}")
    
    print("\n" + "="*50 + "\n")
    
    # Path finding
    print("Finding path from 0 to 7:")
    path = g.find_path(0, 7)
    if path:
        print(f"  Path found: {' -> '.join(map(str, path))}")
    else:
        print("  No path found")
    
    print("\n" + "="*50 + "\n")
    
    # Check path existence
    print("Checking if path exists from 0 to 5:")
    exists = g.has_path(0, 5)
    print(f"  Path exists: {exists}")
    
    print("\n" + "="*50 + "\n")
    
    # Disconnected graph example
    print("Example with disconnected components:")
    g2 = Graph()
    g2.add_edge(0, 1)
    g2.add_edge(1, 2)
    g2.add_edge(3, 4)
    g2.add_edge(4, 5)
    
    print("Graph edges:")
    for vertex, neighbors in sorted(g2.graph.items()):
        print(f"  {vertex} -> {neighbors}")
    
    print("\nDFS on all components:")
    all_visited = g2.dfs_all_components()
    print(f"  All vertices visited: {all_visited}")


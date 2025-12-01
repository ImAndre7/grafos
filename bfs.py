"""
BFS - Breadth-First Search
Explores all neighbors at the current depth before moving to the next depth level.
Time Complexity: O(V + E) where V is vertices and E is edges
"""

from collections import defaultdict, deque


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)
    
    def add_edge(self, u, v):
        """Add an edge from u to v"""
        self.graph[u].append(v)
    
    def bfs(self, start):
        """
        BFS starting from a given vertex
        Returns list of visited vertices in BFS order
        """
        visited = set()
        queue = deque([start])
        visited.add(start)
        result = []
        
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            
            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return result
    
    def bfs_with_levels(self, start):
        """
        BFS that tracks the level/distance of each vertex from start
        Returns dictionary mapping vertex to its level
        """
        visited = {start: 0}
        queue = deque([start])
        
        while queue:
            vertex = queue.popleft()
            current_level = visited[vertex]
            
            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    visited[neighbor] = current_level + 1
                    queue.append(neighbor)
        
        return visited
    
    def shortest_path(self, start, end):
        """
        Find shortest path from start to end using BFS
        Returns the path as a list of vertices, or None if no path exists
        """
        if start == end:
            return [start]
        
        visited = {start}
        queue = deque([(start, [start])])
        
        while queue:
            vertex, path = queue.popleft()
            
            for neighbor in self.graph[vertex]:
                if neighbor == end:
                    return path + [neighbor]
                
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        
        return None
    
    def bfs_all_components(self):
        """
        Perform BFS on all components of the graph
        Returns list of all vertices visited
        """
        # Get all vertices
        all_vertices = set(self.graph.keys())
        for neighbors in self.graph.values():
            all_vertices.update(neighbors)
        
        visited_global = set()
        result = []
        
        for vertex in all_vertices:
            if vertex not in visited_global:
                component = self.bfs(vertex)
                visited_global.update(component)
                result.extend(component)
        
        return result
    
    def is_bipartite(self):
        """
        Check if graph is bipartite using BFS
        Returns True if bipartite, False otherwise
        """
        # Get all vertices
        all_vertices = set(self.graph.keys())
        for neighbors in self.graph.values():
            all_vertices.update(neighbors)
        
        if not all_vertices:
            return True
        
        color = {}
        
        for start in all_vertices:
            if start in color:
                continue
            
            queue = deque([start])
            color[start] = 0
            
            while queue:
                vertex = queue.popleft()
                
                for neighbor in self.graph[vertex]:
                    if neighbor not in color:
                        color[neighbor] = 1 - color[vertex]
                        queue.append(neighbor)
                    elif color[neighbor] == color[vertex]:
                        return False
        
        return True


# Example usage
if __name__ == "__main__":
    print("=== BFS - Breadth-First Search ===\n")
    
    # Create a directed graph
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)
    g.add_edge(1, 4)
    g.add_edge(2, 5)
    g.add_edge(2, 6)
    g.add_edge(3, 7)
    g.add_edge(4, 7)
    
    print("Graph edges:")
    for vertex, neighbors in sorted(g.graph.items()):
        print(f"  {vertex} -> {neighbors}")
    
    print("\n" + "="*50 + "\n")
    
    # Basic BFS
    print("BFS starting from vertex 0:")
    bfs_result = g.bfs(0)
    print(f"  Visited order: {' -> '.join(map(str, bfs_result))}")
    
    print("\n" + "="*50 + "\n")
    
    # BFS with levels
    print("BFS with levels starting from vertex 0:")
    levels = g.bfs_with_levels(0)
    for vertex, level in sorted(levels.items()):
        print(f"  Vertex {vertex}: Level {level}")
    
    print("\n" + "="*50 + "\n")
    
    # Shortest path
    print("Shortest path from 0 to 7:")
    path = g.shortest_path(0, 7)
    if path:
        print(f"  Path: {' -> '.join(map(str, path))}")
        print(f"  Path length: {len(path) - 1}")
    else:
        print("  No path found")
    
    print("\n" + "="*50 + "\n")
    
    # Bipartite check
    print("Checking if graph is bipartite:")
    g_undirected = Graph()
    g_undirected.add_edge(0, 1)
    g_undirected.add_edge(1, 0)
    g_undirected.add_edge(1, 2)
    g_undirected.add_edge(2, 1)
    g_undirected.add_edge(2, 3)
    g_undirected.add_edge(3, 2)
    g_undirected.add_edge(3, 0)
    g_undirected.add_edge(0, 3)
    
    is_bip = g_undirected.is_bipartite()
    print(f"  Is bipartite: {is_bip}")
    
    print("\n" + "="*50 + "\n")
    
    # Disconnected graph
    print("Example with disconnected components:")
    g2 = Graph()
    g2.add_edge(0, 1)
    g2.add_edge(1, 2)
    g2.add_edge(3, 4)
    g2.add_edge(4, 5)
    
    print("Graph edges:")
    for vertex, neighbors in sorted(g2.graph.items()):
        print(f"  {vertex} -> {neighbors}")
    
    print("\nBFS on all components:")
    all_visited = g2.bfs_all_components()
    print(f"  All vertices visited: {all_visited}")


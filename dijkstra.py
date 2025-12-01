"""
Dijkstra's Algorithm - Shortest Paths
Finds the shortest path from a source vertex to all other vertices in a weighted graph.
Works only with non-negative edge weights.
Time Complexity: O((V + E) log V) with min-heap
"""

import heapq
from collections import defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)
        self.vertices = set()
    
    def add_edge(self, u, v, weight):
        """Add a weighted edge from u to v"""
        self.graph[u].append((v, weight))
        self.vertices.add(u)
        self.vertices.add(v)
    
    def dijkstra(self, start):
        """
        Dijkstra's algorithm to find shortest paths from start to all vertices
        Returns dictionary of distances and dictionary of previous vertices
        """
        # Initialize distances with infinity
        distances = {vertex: float('infinity') for vertex in self.vertices}
        distances[start] = 0
        
        # Previous vertex in optimal path
        previous = {vertex: None for vertex in self.vertices}
        
        # Priority queue: (distance, vertex)
        pq = [(0, start)]
        visited = set()
        
        while pq:
            current_distance, current_vertex = heapq.heappop(pq)
            
            # Skip if already visited
            if current_vertex in visited:
                continue
            
            visited.add(current_vertex)
            
            # Explore neighbors
            for neighbor, weight in self.graph[current_vertex]:
                distance = current_distance + weight
                
                # If found shorter path, update
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current_vertex
                    heapq.heappush(pq, (distance, neighbor))
        
        return distances, previous
    
    def shortest_path(self, start, end):
        """
        Find shortest path from start to end
        Returns tuple of (path, distance)
        """
        distances, previous = self.dijkstra(start)
        
        # Reconstruct path
        path = []
        current = end
        
        while current is not None:
            path.append(current)
            current = previous[current]
        
        path.reverse()
        
        # Check if path exists
        if path[0] != start:
            return None, float('infinity')
        
        return path, distances[end]
    
    def dijkstra_with_path(self, start):
        """
        Dijkstra's algorithm that returns both distances and actual paths
        Returns dictionary mapping each vertex to (distance, path)
        """
        distances, previous = self.dijkstra(start)
        result = {}
        
        for vertex in self.vertices:
            # Reconstruct path
            path = []
            current = vertex
            
            while current is not None:
                path.append(current)
                current = previous[current]
            
            path.reverse()
            
            # Only include if path exists
            if path and path[0] == start:
                result[vertex] = (distances[vertex], path)
            else:
                result[vertex] = (float('infinity'), [])
        
        return result


class WeightedGraph:
    """Alternative implementation using adjacency matrix"""
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[0 for _ in range(vertices)] for _ in range(vertices)]
    
    def add_edge(self, u, v, weight):
        """Add a weighted edge from u to v"""
        self.graph[u][v] = weight
    
    def min_distance(self, distances, visited):
        """Find vertex with minimum distance that hasn't been visited"""
        min_dist = float('infinity')
        min_index = -1
        
        for v in range(self.V):
            if distances[v] < min_dist and not visited[v]:
                min_dist = distances[v]
                min_index = v
        
        return min_index
    
    def dijkstra(self, start):
        """
        Dijkstra's algorithm using adjacency matrix
        Returns list of distances from start to all vertices
        """
        distances = [float('infinity')] * self.V
        distances[start] = 0
        visited = [False] * self.V
        
        for _ in range(self.V):
            u = self.min_distance(distances, visited)
            
            if u == -1:
                break
            
            visited[u] = True
            
            # Update distances of neighbors
            for v in range(self.V):
                if (self.graph[u][v] > 0 and 
                    not visited[v] and 
                    distances[u] != float('infinity') and
                    distances[u] + self.graph[u][v] < distances[v]):
                    distances[v] = distances[u] + self.graph[u][v]
        
        return distances


# Example usage
if __name__ == "__main__":
    print("=== Dijkstra's Algorithm - Shortest Paths ===\n")
    
    # Create a weighted directed graph
    g = Graph()
    g.add_edge(0, 1, 4)
    g.add_edge(0, 2, 1)
    g.add_edge(2, 1, 2)
    g.add_edge(1, 3, 1)
    g.add_edge(2, 3, 5)
    g.add_edge(3, 4, 3)
    g.add_edge(1, 4, 6)
    
    print("Graph edges (vertex -> vertex: weight):")
    for vertex, neighbors in sorted(g.graph.items()):
        for neighbor, weight in neighbors:
            print(f"  {vertex} -> {neighbor}: {weight}")
    
    print("\n" + "="*50 + "\n")
    
    # Find shortest paths from vertex 0
    start_vertex = 0
    print(f"Shortest distances from vertex {start_vertex}:")
    distances, previous = g.dijkstra(start_vertex)
    
    for vertex in sorted(distances.keys()):
        dist = distances[vertex]
        if dist == float('infinity'):
            print(f"  To vertex {vertex}: No path")
        else:
            print(f"  To vertex {vertex}: {dist}")
    
    print("\n" + "="*50 + "\n")
    
    # Find specific shortest path
    end_vertex = 4
    print(f"Shortest path from {start_vertex} to {end_vertex}:")
    path, distance = g.shortest_path(start_vertex, end_vertex)
    
    if path:
        print(f"  Path: {' -> '.join(map(str, path))}")
        print(f"  Total distance: {distance}")
    else:
        print("  No path found")
    
    print("\n" + "="*50 + "\n")
    
    # Show all paths from start vertex
    print(f"All shortest paths from vertex {start_vertex}:")
    all_paths = g.dijkstra_with_path(start_vertex)
    
    for vertex in sorted(all_paths.keys()):
        distance, path = all_paths[vertex]
        if distance != float('infinity'):
            print(f"  To {vertex}: {' -> '.join(map(str, path))} (distance: {distance})")
        else:
            print(f"  To {vertex}: No path")
    
    print("\n" + "="*50 + "\n")
    
    # Example with adjacency matrix implementation
    print("Example using adjacency matrix:")
    g2 = WeightedGraph(5)
    g2.add_edge(0, 1, 10)
    g2.add_edge(0, 4, 5)
    g2.add_edge(1, 2, 1)
    g2.add_edge(1, 4, 2)
    g2.add_edge(2, 3, 4)
    g2.add_edge(3, 0, 7)
    g2.add_edge(3, 2, 6)
    g2.add_edge(4, 1, 3)
    g2.add_edge(4, 2, 9)
    g2.add_edge(4, 3, 2)
    
    print("\nShortest distances from vertex 0:")
    distances2 = g2.dijkstra(0)
    for i, dist in enumerate(distances2):
        if dist == float('infinity'):
            print(f"  To vertex {i}: No path")
        else:
            print(f"  To vertex {i}: {dist}")


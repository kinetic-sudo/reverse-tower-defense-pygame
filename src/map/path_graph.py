"""Graph representation for pathfinding"""

import networkx as nx

class PathGraph:
    """Graph structure for efficient pathfinding"""
    
    def __init__(self, grid):
        self.grid = grid
        self.height = len(grid)
        self.width = len(grid[0]) if grid else 0
        self.graph = nx.Graph()
        self.build_graph()
    
    def build_graph(self):
        """Build graph from grid"""
        # Add nodes
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] != 1:  # Not an obstacle
                    self.graph.add_node((x, y))
        
        # Add edges
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] != 1:
                    # Add edges to neighbors
                    for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                        nx, ny = x + dx, y + dy
                        if (0 <= nx < self.width and 0 <= ny < self.height and
                            self.grid[ny][nx] != 1):
                            self.graph.add_edge((x, y), (nx, ny), weight=1)
    
    def find_shortest_path(self, start, goal):
        """Find shortest path using networkx"""
        try:
            path = nx.shortest_path(self.graph, start, goal, weight='weight')
            return path
        except nx.NetworkXNoPath:
            return []
    
    def find_all_paths(self, start, goal, cutoff=None):
        """Find all simple paths"""
        try:
            paths = list(nx.all_simple_paths(self.graph, start, goal, cutoff=cutoff))
            return paths
        except nx.NetworkXNoPath:
            return []
    
    def get_alternative_paths(self, start, goal, num_paths=3):
        """Get multiple alternative paths"""
        all_paths = self.find_all_paths(start, goal, cutoff=self.width + self.height)
        
        # Sort by length
        all_paths.sort(key=len)
        
        return all_paths[:num_paths]
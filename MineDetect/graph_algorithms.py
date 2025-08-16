import heapq
import networkx as nx
from collections import defaultdict
import json
import math
from app import db
from models import Terminal, Route

class RouteOptimizer:
    """Graph-based route optimization using Dijkstra and A* algorithms"""

    def __init__(self):
        self.graph = None
        self.terminals = {}
        self._graph_built = False

    def build_graph(self):
        """Build the river navigation graph from database"""
        if self._graph_built:
            return

        self.graph = nx.DiGraph()  # Directed graph for river routes

        # Load terminals - store essential data instead of objects to avoid session issues
        terminals = Terminal.query.all()
        for terminal in terminals:
            self.terminals[terminal.id] = {
                'id': terminal.id,
                'name': terminal.name,
                'code': terminal.code,
                'latitude': terminal.latitude,
                'longitude': terminal.longitude,
                'district': terminal.district
            }
            self.graph.add_node(terminal.id, 
                               lat=terminal.latitude, 
                               lon=terminal.longitude,
                               name=terminal.name)

        # Load routes
        routes = Route.query.all()
        for route in routes:
            # Add edge with weight as distance (can be modified for fuel cost, time, etc.)
            weight = route.distance_km

            # Adjust weight based on difficulty level
            if route.difficulty_level == 'hard':
                weight *= 1.5
            elif route.difficulty_level == 'easy':
                weight *= 0.8

            self.graph.add_edge(route.from_terminal_id, route.to_terminal_id, weight=weight, distance=route.distance_km)
            
        self._graph_built = True

    def heuristic(self, a, b):
        """Heuristic function for A* algorithm (Euclidean distance)"""
        lat1 = self.terminals[a]['latitude']
        lon1 = self.terminals[a]['longitude']
        lat2 = self.terminals[b]['latitude']
        lon2 = self.terminals[b]['longitude']
        return math.sqrt((lat2 - lat1)**2 + (lon2 - lon1)**2) * 111  # Rough km conversion

    def find_optimal_route(self, start_id, end_id):
        """Find the optimal route using A* algorithm"""
        self.build_graph()
        
        try:
            path = nx.astar_path(self.graph, start_id, end_id, heuristic=self.heuristic, weight='weight')
            path_length = nx.astar_path_length(self.graph, start_id, end_id, heuristic=self.heuristic, weight='weight')
            
            route_details = self.process_path_result(path, path_length)
            return route_details

        except nx.NetworkXNoPath:
            return None
        except Exception as e:
            print(f"Error finding optimal route: {e}")
            return None
            
    def process_path_result(self, path, path_length):
        """Helper function to format path results"""
        route_coordinates = []
        route_details = []
        total_distance = 0
        
        for i in range(len(path)):
            node_id = path[i]
            terminal = self.terminals.get(node_id)
            if not terminal:
                continue
            
            route_coordinates.append([terminal['latitude'], terminal['longitude']])
            route_details.append({
                'name': terminal['name'],
                'code': terminal['code'],
                'district': terminal['district']
            })
            
            if i > 0:
                prev_id = path[i-1]
                edge_data = self.graph.get_edge_data(prev_id, node_id)
                if edge_data:
                    total_distance += edge_data.get('distance', 0)
        
        return {
            'total_distance_km': total_distance,
            'route_path': route_details,
            'route_coordinates': route_coordinates
        }
        
    def find_alternative_routes(self, start_id, end_id, top_k=3):
        """Find alternative routes (not yet implemented)"""
        # This is a placeholder for future implementation
        return []

    def get_route_statistics(self):
        """Get statistics about the route network"""
        self.build_graph()
        if not self.graph:
            return {}

        return {
            'total_terminals': self.graph.number_of_nodes(),
            'total_routes': self.graph.number_of_edges(),
            'average_degree': sum(dict(self.graph.degree()).values()) / self.graph.number_of_nodes(),
            'is_connected': nx.is_connected(self.graph.to_undirected()),
            'diameter': nx.diameter(self.graph.to_undirected()) if nx.is_connected(self.graph.to_undirected()) else 'N/A'
        }

"""
Spatial Mode: Hypergraph-Based Entity-Relation Topology

Implements spatial computing for legal entity-relation analysis,
using hypergraph structures for multi-dimensional relationship mapping.
"""

import numpy as np
from typing import Dict, List, Any, Optional, Set, Tuple
from dataclasses import dataclass, field
from enum import Enum
import json


class TopologyType(Enum):
    """Types of spatial topology"""
    HIERARCHICAL = "hierarchical"
    PEER_TO_PEER = "peer_to_peer"
    NEURAL_GUIDED = "neural_guided"
    HYPERGRAPH = "hypergraph"


@dataclass
class HyperEdge:
    """Hyperedge connecting multiple nodes"""
    edge_id: str
    node_ids: Set[str]
    edge_type: str
    weight: float = 1.0
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SpatialNode:
    """Node in spatial topology"""
    node_id: str
    node_type: str
    position: np.ndarray  # Spatial coordinates
    embedding: np.ndarray  # Neural embedding
    neighbors: Set[str] = field(default_factory=set)
    hyperedges: Set[str] = field(default_factory=set)
    metadata: Dict[str, Any] = field(default_factory=dict)


class SpatialMode:
    """
    Spatial Mode for Hypergraph-Based Analysis
    
    Implements:
    - Hypergraph topology for multi-way relations
    - Spatial embeddings for entity positioning
    - Neighborhood computations
    - Topological analysis
    """
    
    def __init__(self, dimensions: int = 3, embedding_dim: int = 64):
        self.dimensions = dimensions
        self.embedding_dim = embedding_dim
        self.nodes: Dict[str, SpatialNode] = {}
        self.hyperedges: Dict[str, HyperEdge] = {}
        self.adjacency_matrix: Optional[np.ndarray] = None
        self.incidence_matrix: Optional[np.ndarray] = None
    
    def add_node(self, node_id: str, node_type: str, 
                 embedding: Optional[np.ndarray] = None,
                 position: Optional[np.ndarray] = None,
                 metadata: Optional[Dict[str, Any]] = None) -> SpatialNode:
        """Add a node to the spatial topology"""
        if embedding is None:
            embedding = np.random.randn(self.embedding_dim) * 0.1
        if position is None:
            position = np.random.randn(self.dimensions)
        
        node = SpatialNode(
            node_id=node_id,
            node_type=node_type,
            position=position,
            embedding=embedding,
            metadata=metadata or {}
        )
        self.nodes[node_id] = node
        return node
    
    def add_hyperedge(self, edge_id: str, node_ids: List[str],
                      edge_type: str, weight: float = 1.0,
                      metadata: Optional[Dict[str, Any]] = None) -> HyperEdge:
        """Add a hyperedge connecting multiple nodes"""
        node_set = set(node_ids)
        
        # Validate nodes exist
        for nid in node_set:
            if nid not in self.nodes:
                raise ValueError(f"Node {nid} not found")
        
        hyperedge = HyperEdge(
            edge_id=edge_id,
            node_ids=node_set,
            edge_type=edge_type,
            weight=weight,
            metadata=metadata or {}
        )
        self.hyperedges[edge_id] = hyperedge
        
        # Update node hyperedge references
        for nid in node_set:
            self.nodes[nid].hyperedges.add(edge_id)
            # Update neighbors
            self.nodes[nid].neighbors.update(node_set - {nid})
        
        # Invalidate cached matrices
        self.adjacency_matrix = None
        self.incidence_matrix = None
        
        return hyperedge
    
    def get_neighbors(self, node_id: str, depth: int = 1) -> Set[str]:
        """Get neighbors up to specified depth"""
        if node_id not in self.nodes:
            return set()
        
        visited = {node_id}
        frontier = {node_id}
        
        for _ in range(depth):
            new_frontier = set()
            for nid in frontier:
                if nid in self.nodes:
                    new_frontier.update(self.nodes[nid].neighbors)
            new_frontier -= visited
            visited.update(new_frontier)
            frontier = new_frontier
        
        return visited - {node_id}
    
    def compute_adjacency_matrix(self) -> np.ndarray:
        """Compute adjacency matrix from hypergraph"""
        if self.adjacency_matrix is not None:
            return self.adjacency_matrix
        
        n = len(self.nodes)
        node_list = list(self.nodes.keys())
        node_idx = {nid: i for i, nid in enumerate(node_list)}
        
        adj = np.zeros((n, n))
        
        for hyperedge in self.hyperedges.values():
            node_ids = list(hyperedge.node_ids)
            for i, nid1 in enumerate(node_ids):
                for nid2 in node_ids[i+1:]:
                    idx1, idx2 = node_idx[nid1], node_idx[nid2]
                    adj[idx1, idx2] = hyperedge.weight
                    adj[idx2, idx1] = hyperedge.weight
        
        self.adjacency_matrix = adj
        return adj
    
    def compute_incidence_matrix(self) -> np.ndarray:
        """Compute incidence matrix (nodes x hyperedges)"""
        if self.incidence_matrix is not None:
            return self.incidence_matrix
        
        n = len(self.nodes)
        m = len(self.hyperedges)
        node_list = list(self.nodes.keys())
        edge_list = list(self.hyperedges.keys())
        node_idx = {nid: i for i, nid in enumerate(node_list)}
        
        inc = np.zeros((n, m))
        
        for j, eid in enumerate(edge_list):
            hyperedge = self.hyperedges[eid]
            for nid in hyperedge.node_ids:
                inc[node_idx[nid], j] = hyperedge.weight
        
        self.incidence_matrix = inc
        return inc
    
    def compute_laplacian(self) -> np.ndarray:
        """Compute hypergraph Laplacian matrix"""
        adj = self.compute_adjacency_matrix()
        degree = np.diag(adj.sum(axis=1))
        return degree - adj
    
    def spatial_clustering(self, n_clusters: int = 5) -> Dict[str, int]:
        """Cluster nodes based on spatial topology"""
        if len(self.nodes) < n_clusters:
            return {nid: 0 for nid in self.nodes}
        
        # Use spectral clustering on Laplacian
        laplacian = self.compute_laplacian()
        
        # Compute eigenvalues and eigenvectors
        eigenvalues, eigenvectors = np.linalg.eigh(laplacian)
        
        # Use first k eigenvectors for clustering
        features = eigenvectors[:, :n_clusters]
        
        # Simple k-means clustering
        node_list = list(self.nodes.keys())
        centroids = features[np.random.choice(len(features), n_clusters, replace=False)]
        
        for _ in range(10):  # K-means iterations
            # Assign clusters
            distances = np.linalg.norm(features[:, np.newaxis] - centroids, axis=2)
            assignments = np.argmin(distances, axis=1)
            
            # Update centroids
            for k in range(n_clusters):
                mask = assignments == k
                if mask.sum() > 0:
                    centroids[k] = features[mask].mean(axis=0)
        
        return {node_list[i]: int(assignments[i]) for i in range(len(node_list))}
    
    def compute_centrality(self) -> Dict[str, float]:
        """Compute node centrality scores"""
        adj = self.compute_adjacency_matrix()
        node_list = list(self.nodes.keys())
        
        # Degree centrality
        degree = adj.sum(axis=1)
        max_degree = degree.max() if degree.max() > 0 else 1
        
        return {node_list[i]: float(degree[i] / max_degree) 
                for i in range(len(node_list))}
    
    def find_connected_components(self) -> List[Set[str]]:
        """Find connected components in hypergraph"""
        visited = set()
        components = []
        
        for node_id in self.nodes:
            if node_id not in visited:
                component = set()
                stack = [node_id]
                
                while stack:
                    current = stack.pop()
                    if current not in visited:
                        visited.add(current)
                        component.add(current)
                        stack.extend(self.nodes[current].neighbors - visited)
                
                components.append(component)
        
        return components
    
    def compute_node_embedding_similarity(self, node1: str, node2: str) -> float:
        """Compute cosine similarity between node embeddings"""
        if node1 not in self.nodes or node2 not in self.nodes:
            return 0.0
        
        emb1 = self.nodes[node1].embedding
        emb2 = self.nodes[node2].embedding
        
        norm1 = np.linalg.norm(emb1)
        norm2 = np.linalg.norm(emb2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return float(np.dot(emb1, emb2) / (norm1 * norm2))
    
    def spatial_distance(self, node1: str, node2: str) -> float:
        """Compute Euclidean distance between nodes"""
        if node1 not in self.nodes or node2 not in self.nodes:
            return float('inf')
        
        pos1 = self.nodes[node1].position
        pos2 = self.nodes[node2].position
        
        return float(np.linalg.norm(pos1 - pos2))
    
    def update_positions_force_directed(self, iterations: int = 100,
                                        k: float = 1.0,
                                        cooling: float = 0.95) -> None:
        """Update node positions using force-directed layout"""
        if len(self.nodes) < 2:
            return
        
        node_list = list(self.nodes.keys())
        n = len(node_list)
        
        # Initialize positions
        positions = np.array([self.nodes[nid].position for nid in node_list])
        
        temperature = 1.0
        
        for _ in range(iterations):
            forces = np.zeros_like(positions)
            
            # Repulsive forces between all pairs
            for i in range(n):
                for j in range(i + 1, n):
                    diff = positions[i] - positions[j]
                    dist = np.linalg.norm(diff) + 0.01
                    force = k * k / dist
                    direction = diff / dist
                    forces[i] += force * direction
                    forces[j] -= force * direction
            
            # Attractive forces along edges
            adj = self.compute_adjacency_matrix()
            for i in range(n):
                for j in range(n):
                    if adj[i, j] > 0:
                        diff = positions[j] - positions[i]
                        dist = np.linalg.norm(diff) + 0.01
                        force = dist * dist / k
                        direction = diff / dist
                        forces[i] += force * direction * adj[i, j]
            
            # Apply forces with temperature
            positions += np.clip(forces, -temperature, temperature)
            temperature *= cooling
        
        # Update node positions
        for i, nid in enumerate(node_list):
            self.nodes[nid].position = positions[i]
    
    def export_topology(self) -> Dict[str, Any]:
        """Export topology as dictionary"""
        return {
            'nodes': [
                {
                    'node_id': node.node_id,
                    'node_type': node.node_type,
                    'position': node.position.tolist(),
                    'neighbors': list(node.neighbors),
                    'hyperedges': list(node.hyperedges),
                    'metadata': node.metadata
                }
                for node in self.nodes.values()
            ],
            'hyperedges': [
                {
                    'edge_id': edge.edge_id,
                    'node_ids': list(edge.node_ids),
                    'edge_type': edge.edge_type,
                    'weight': edge.weight,
                    'metadata': edge.metadata
                }
                for edge in self.hyperedges.values()
            ],
            'statistics': {
                'node_count': len(self.nodes),
                'hyperedge_count': len(self.hyperedges),
                'dimensions': self.dimensions,
                'embedding_dim': self.embedding_dim
            }
        }
    
    def load_from_entities_relations(self, entities: List[Dict[str, Any]],
                                     relations: List[Dict[str, Any]]) -> None:
        """Load topology from entity-relation data"""
        # Add entities as nodes
        for entity in entities:
            entity_id = entity.get('entity_id', entity.get('id', 'unknown'))
            entity_type = entity.get('entity_type', entity.get('type', 'unknown'))
            self.add_node(entity_id, entity_type, metadata=entity)
        
        # Add relations as hyperedges
        for relation in relations:
            rel_id = relation.get('relation_id', relation.get('id', 'unknown'))
            rel_type = relation.get('relation_type', relation.get('type', 'unknown'))
            source = relation.get('source_id', relation.get('source', ''))
            target = relation.get('target_id', relation.get('target', ''))
            
            # Handle multi-entity relations
            entities_involved = relation.get('entities_involved', [source, target])
            entities_involved = [e for e in entities_involved if e in self.nodes]
            
            if len(entities_involved) >= 2:
                self.add_hyperedge(rel_id, entities_involved, rel_type,
                                  metadata=relation)

"""
Multi-Repository Hypergraph Constructor
LexRexHGNN - Legal Hypergraph Neural Network

This module constructs unified hypergraphs from multiple legal case repositories,
enabling cross-repository analysis and evidence correlation.
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict


@dataclass
class RepositoryConfig:
    """Configuration for a repository to analyze."""
    owner: str
    name: str
    language: str
    description: str
    local_path: Optional[str] = None
    
    @property
    def full_name(self) -> str:
        return f"{self.owner}/{self.name}"


@dataclass
class HypergraphNode:
    """A node in the hypergraph."""
    id: str
    type: str
    name: str
    repository: str
    attributes: Dict[str, Any]
    evidence_strength: str = "moderate"
    criminal_threshold: Optional[str] = None


@dataclass
class HypergraphEdge:
    """An edge in the hypergraph."""
    id: str
    type: str
    source: str
    target: str
    repository: str
    attributes: Dict[str, Any]
    weight: float = 1.0


class MultiRepoHypergraphConstructor:
    """
    Constructs a unified hypergraph from multiple repositories.
    
    Supports:
    - Entity resolution across repositories
    - Relation mapping with evidence linking
    - Event correlation and timeline synchronization
    - Cross-repository relationship detection
    """
    
    DEFAULT_REPOSITORIES = [
        RepositoryConfig("cogpy", "ad-res-j7", "JavaScript", "Extended evidence repository"),
        RepositoryConfig("cogpy", "revstream1", "Python", "Revenue Stream case data models"),
    ]
    
    def __init__(self, repositories: Optional[List[RepositoryConfig]] = None):
        self.repositories = repositories or self.DEFAULT_REPOSITORIES
        self.nodes: Dict[str, HypergraphNode] = {}
        self.edges: List[HypergraphEdge] = []
        self.cross_repo_nodes: Dict[str, Dict] = {}
        self.cross_repo_edges: List[Dict] = []
        self.metadata = {
            "type": "multi_repository_hypergraph",
            "version": "1.0.0",
            "constructor": "LexRexHGNN.MultiRepoHypergraphConstructor",
            "created": datetime.now().isoformat()
        }
    
    def construct(self, workspace: str = "/tmp/repos", skip_clone: bool = True) -> Dict:
        """
        Construct the unified hypergraph.
        
        Args:
            workspace: Directory for cloned repositories
            skip_clone: If True, use existing local repositories
            
        Returns:
            Complete hypergraph structure as dictionary
        """
        print(f"[LexRexHGNN] Starting hypergraph construction...")
        print(f"[LexRexHGNN] Repositories: {[r.full_name for r in self.repositories]}")
        
        # Phase 1: Repository discovery
        self._discover_repositories(workspace, skip_clone)
        
        # Phase 2: Individual repository analysis
        for repo in self.repositories:
            self._analyze_repository(repo)
        
        # Phase 3: Cross-repository relationship detection
        self._detect_cross_repo_relationships()
        
        # Phase 4: Compute unified metrics
        metrics = self._compute_unified_metrics()
        
        return self._build_hypergraph(metrics)
    
    def _discover_repositories(self, workspace: str, skip_clone: bool):
        """Discover and prepare repositories for analysis."""
        os.makedirs(workspace, exist_ok=True)
        
        for repo in self.repositories:
            local_path = os.path.join(workspace, repo.name)
            if os.path.exists(local_path):
                repo.local_path = local_path
                print(f"[LexRexHGNN] Found local repository: {repo.full_name}")
            elif not skip_clone:
                # Clone repository
                os.system(f"git clone https://github.com/{repo.full_name}.git {local_path}")
                repo.local_path = local_path
                print(f"[LexRexHGNN] Cloned repository: {repo.full_name}")
            else:
                print(f"[LexRexHGNN] Warning: Repository not found: {repo.full_name}")
    
    def _analyze_repository(self, repo: RepositoryConfig):
        """Analyze a single repository and extract nodes/edges."""
        if not repo.local_path or not os.path.exists(repo.local_path):
            return
        
        print(f"[LexRexHGNN] Analyzing: {repo.full_name}")
        
        # Load entities if available
        entities_path = os.path.join(repo.local_path, "data_models", "entities", "entities.json")
        if os.path.exists(entities_path):
            self._load_entities(entities_path, repo)
        
        # Load relations if available
        relations_path = os.path.join(repo.local_path, "data_models", "relations", "relations.json")
        if os.path.exists(relations_path):
            self._load_relations(relations_path, repo)
        
        # Load events if available
        events_path = os.path.join(repo.local_path, "data_models", "events", "events.json")
        if os.path.exists(events_path):
            self._load_events(events_path, repo)
    
    def _load_entities(self, path: str, repo: RepositoryConfig):
        """Load entities from a repository."""
        try:
            with open(path, 'r') as f:
                data = json.load(f)
            
            entities = data.get("entities", {})
            
            # Process persons
            for person in entities.get("persons", []):
                node = HypergraphNode(
                    id=person.get("entity_id"),
                    type="person",
                    name=person.get("name"),
                    repository=repo.full_name,
                    attributes=person,
                    evidence_strength=person.get("evidence_strength", "moderate"),
                    criminal_threshold=person.get("criminal_threshold")
                )
                self.nodes[node.id] = node
            
            # Process organizations
            for org in entities.get("organizations", []):
                node = HypergraphNode(
                    id=org.get("entity_id"),
                    type="organization",
                    name=org.get("name"),
                    repository=repo.full_name,
                    attributes=org,
                    evidence_strength=org.get("evidence_strength", "moderate")
                )
                self.nodes[node.id] = node
            
            print(f"[LexRexHGNN] Loaded {len(self.nodes)} entities from {repo.name}")
            
        except Exception as e:
            print(f"[LexRexHGNN] Error loading entities: {e}")
    
    def _load_relations(self, path: str, repo: RepositoryConfig):
        """Load relations from a repository."""
        try:
            with open(path, 'r') as f:
                data = json.load(f)
            
            relations = data.get("relations", {})
            
            for rel_type, rel_list in relations.items():
                if isinstance(rel_list, list):
                    for rel in rel_list:
                        edge = HypergraphEdge(
                            id=rel.get("relation_id"),
                            type=rel.get("relation_type", rel_type),
                            source=rel.get("source_entity") or rel.get("from_entity"),
                            target=rel.get("target_entity") or rel.get("to_entity"),
                            repository=repo.full_name,
                            attributes=rel,
                            weight=rel.get("confidence", 1.0)
                        )
                        self.edges.append(edge)
            
            print(f"[LexRexHGNN] Loaded {len(self.edges)} relations from {repo.name}")
            
        except Exception as e:
            print(f"[LexRexHGNN] Error loading relations: {e}")
    
    def _load_events(self, path: str, repo: RepositoryConfig):
        """Load events from a repository."""
        try:
            with open(path, 'r') as f:
                data = json.load(f)
            
            events = data.get("events", [])
            
            for event in events:
                node = HypergraphNode(
                    id=event.get("event_id"),
                    type="event",
                    name=event.get("description", event.get("event_id")),
                    repository=repo.full_name,
                    attributes=event,
                    evidence_strength=event.get("evidence_strength", "moderate"),
                    criminal_threshold=event.get("criminal_threshold")
                )
                self.nodes[node.id] = node
            
            print(f"[LexRexHGNN] Loaded {len(events)} events from {repo.name}")
            
        except Exception as e:
            print(f"[LexRexHGNN] Error loading events: {e}")
    
    def _detect_cross_repo_relationships(self):
        """Detect relationships that span multiple repositories."""
        # Group nodes by name for cross-repo detection
        name_to_nodes: Dict[str, List[HypergraphNode]] = {}
        
        for node in self.nodes.values():
            name = node.name.lower() if node.name else ""
            if name not in name_to_nodes:
                name_to_nodes[name] = []
            name_to_nodes[name].append(node)
        
        # Find nodes that appear in multiple repositories
        for name, nodes in name_to_nodes.items():
            repos = set(n.repository for n in nodes)
            if len(repos) > 1:
                cross_node = {
                    "id": f"CROSS_{nodes[0].id}",
                    "type": f"cross_repo_{nodes[0].type}",
                    "name": name,
                    "repositories": list(repos),
                    "instance_count": len(nodes),
                    "instances": [(n.repository, n.id) for n in nodes]
                }
                self.cross_repo_nodes[cross_node["id"]] = cross_node
        
        print(f"[LexRexHGNN] Detected {len(self.cross_repo_nodes)} cross-repository nodes")
    
    def _compute_unified_metrics(self) -> Dict:
        """Compute unified metrics across all repositories."""
        node_types = {}
        edge_types = {}
        evidence_strength_dist = {"conclusive": 0, "strong": 0, "moderate": 0}
        criminal_threshold_count = 0
        
        for node in self.nodes.values():
            node_types[node.type] = node_types.get(node.type, 0) + 1
            if node.evidence_strength in evidence_strength_dist:
                evidence_strength_dist[node.evidence_strength] += 1
            if node.criminal_threshold:
                criminal_threshold_count += 1
        
        for edge in self.edges:
            edge_types[edge.type] = edge_types.get(edge.type, 0) + 1
        
        return {
            "total_repositories": len(self.repositories),
            "total_nodes": len(self.nodes),
            "total_edges": len(self.edges),
            "cross_repo_nodes": len(self.cross_repo_nodes),
            "cross_repo_edges": len(self.cross_repo_edges),
            "node_types": node_types,
            "edge_types": edge_types,
            "evidence_strength_distribution": evidence_strength_dist,
            "criminal_threshold_nodes": criminal_threshold_count
        }
    
    def _build_hypergraph(self, metrics: Dict) -> Dict:
        """Build the final hypergraph structure."""
        return {
            "metadata": {
                **self.metadata,
                "repositories": [r.full_name for r in self.repositories],
                "timestamp": datetime.now().isoformat()
            },
            "nodes": {k: asdict(v) for k, v in self.nodes.items()},
            "edges": [asdict(e) for e in self.edges],
            "cross_repo_nodes": self.cross_repo_nodes,
            "cross_repo_edges": self.cross_repo_edges,
            "unified_metrics": metrics
        }
    
    def save(self, output_path: str):
        """Save the hypergraph to a JSON file."""
        hypergraph = self._build_hypergraph(self._compute_unified_metrics())
        
        with open(output_path, 'w') as f:
            json.dump(hypergraph, f, indent=2, default=str)
        
        print(f"[LexRexHGNN] Hypergraph saved to: {output_path}")
    
    def print_summary(self):
        """Print a summary of the constructed hypergraph."""
        metrics = self._compute_unified_metrics()
        
        print("\n" + "="*60)
        print("LexRexHGNN - Hypergraph Construction Summary")
        print("="*60)
        print(f"Repositories analyzed: {metrics['total_repositories']}")
        print(f"Total nodes: {metrics['total_nodes']}")
        print(f"Total edges: {metrics['total_edges']}")
        print(f"Cross-repo nodes: {metrics['cross_repo_nodes']}")
        print(f"Criminal threshold nodes: {metrics['criminal_threshold_nodes']}")
        print("\nNode types:")
        for node_type, count in metrics['node_types'].items():
            print(f"  - {node_type}: {count}")
        print("\nEvidence strength distribution:")
        for strength, count in metrics['evidence_strength_distribution'].items():
            print(f"  - {strength}: {count}")
        print("="*60)


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Construct multi-repository hypergraph")
    parser.add_argument("--workspace", default="/tmp/repos", help="Workspace directory")
    parser.add_argument("--output", default="unified_hypergraph.json", help="Output file")
    parser.add_argument("--skip-clone", action="store_true", help="Skip repository cloning")
    
    args = parser.parse_args()
    
    constructor = MultiRepoHypergraphConstructor()
    constructor.construct(workspace=args.workspace, skip_clone=args.skip_clone)
    constructor.save(args.output)
    constructor.print_summary()

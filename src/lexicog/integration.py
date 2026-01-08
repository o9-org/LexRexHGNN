"""
LexiCog Integration Module

Integrates all components of the LexiCog framework:
- LexiCog Engine (neural-symbolic core)
- Spatial Mode (hypergraph topology)
- Agentic Mode (autonomous agents)
- Tensor-Logic Processor (neuro-symbolic reasoning)
- Legislative Corpus (legal framework)

Optimized for entity-relation model analysis in legal contexts.
"""

import json
import numpy as np
from typing import Dict, List, Any, Optional
from datetime import datetime
from pathlib import Path

from .engine import LexiCogEngine, ReasoningMode
from .spatial import SpatialMode, TopologyType
from .agentic import AgenticMode, AgentRole, OrchestrationStrategy
from .tensor_logic import TensorLogicProcessor, LegalPredicate
from .legislative import LegislativeCorpus, LegislativeAnalyzer, LegislativeAct


class LexiCogFramework:
    """
    Unified LexiCog Framework
    
    Integrates all neuro-symbolic components for comprehensive
    legal entity-relation analysis.
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        
        # Initialize components
        self.engine = LexiCogEngine(config)
        self.spatial = SpatialMode(
            dimensions=config.get('spatial_dimensions', 3),
            embedding_dim=config.get('embedding_dim', 64)
        )
        self.agentic = AgenticMode(config)
        self.tensor_logic = TensorLogicProcessor(
            embedding_dim=config.get('embedding_dim', 64)
        )
        self.corpus = LegislativeCorpus(
            embedding_dim=config.get('embedding_dim', 64)
        )
        self.analyzer = LegislativeAnalyzer(self.corpus)
        
        # State tracking
        self.loaded_entities = []
        self.loaded_relations = []
        self.loaded_events = []
        self.analysis_results = []
    
    def load_data_models(self, entities_path: str, relations_path: str,
                        events_path: Optional[str] = None) -> Dict[str, int]:
        """Load entity-relation models from JSON files"""
        counts = {'entities': 0, 'relations': 0, 'events': 0}
        
        # Load entities
        with open(entities_path, 'r') as f:
            entities_data = json.load(f)
            if isinstance(entities_data, dict):
                entities = entities_data.get('entities', [])
            else:
                entities = entities_data
        
        for entity in entities:
            self.engine.create_entity_embedding(entity)
            self.spatial.add_node(
                entity.get('entity_id', entity.get('id', 'unknown')),
                entity.get('entity_type', entity.get('type', 'unknown')),
                metadata=entity
            )
            self.loaded_entities.append(entity)
            counts['entities'] += 1
        
        # Load relations
        with open(relations_path, 'r') as f:
            relations_data = json.load(f)
            if isinstance(relations_data, dict):
                relations = relations_data.get('relations', [])
            else:
                relations = relations_data
        
        for relation in relations:
            self.engine.create_relation_embedding(relation)
            
            # Add to spatial topology
            source = relation.get('source_id', relation.get('source', ''))
            target = relation.get('target_id', relation.get('target', ''))
            rel_id = relation.get('relation_id', relation.get('id', 'unknown'))
            rel_type = relation.get('relation_type', relation.get('type', 'unknown'))
            
            if source in self.spatial.nodes and target in self.spatial.nodes:
                try:
                    self.spatial.add_hyperedge(
                        rel_id, [source, target], rel_type,
                        metadata=relation
                    )
                except ValueError:
                    pass  # Skip if nodes don't exist
            
            self.loaded_relations.append(relation)
            counts['relations'] += 1
        
        # Load events if provided
        if events_path:
            with open(events_path, 'r') as f:
                events_data = json.load(f)
                if isinstance(events_data, dict):
                    events = events_data.get('events', [])
                else:
                    events = events_data
            
            for event in events:
                self.loaded_events.append(event)
                counts['events'] += 1
        
        return counts
    
    def create_agent_team(self) -> List[str]:
        """Create default legal analysis agent team"""
        team_config = {
            'investigator': 2,
            'prosecutor': 1,
            'analyst': 2,
            'validator': 1,
            'orchestrator': 1
        }
        
        agents = self.agentic.create_agent_team(team_config)
        return [a.agent_id for a in agents]
    
    def analyze_entity(self, entity_id: str) -> Dict[str, Any]:
        """Comprehensive analysis of an entity"""
        results = {
            'entity_id': entity_id,
            'timestamp': datetime.now().isoformat(),
            'neural_analysis': None,
            'spatial_analysis': None,
            'legal_analysis': None,
            'agent_analysis': None
        }
        
        # Neural analysis
        if entity_id in self.engine.entity_embeddings:
            results['neural_analysis'] = self.engine.analyze_entity_relations(entity_id)
        
        # Spatial analysis
        if entity_id in self.spatial.nodes:
            neighbors = self.spatial.get_neighbors(entity_id, depth=2)
            centrality = self.spatial.compute_centrality()
            
            results['spatial_analysis'] = {
                'neighbors': list(neighbors),
                'neighbor_count': len(neighbors),
                'centrality': centrality.get(entity_id, 0.0),
                'hyperedge_count': len(self.spatial.nodes[entity_id].hyperedges)
            }
        
        # Legal analysis
        entity_data = next(
            (e for e in self.loaded_entities 
             if e.get('entity_id', e.get('id')) == entity_id),
            None
        )
        
        if entity_data:
            # Find events involving this entity
            entity_events = [
                e for e in self.loaded_events
                if entity_id in e.get('entities_involved', []) or
                   entity_id in e.get('perpetrators', [])
            ]
            
            results['legal_analysis'] = self.analyzer.analyze_entity_violations(
                entity_data, entity_events
            )
        
        # Agent analysis
        if self.agentic.agents:
            environment = {
                'entity_id': entity_id,
                'entities': self.loaded_entities,
                'relations': self.loaded_relations,
                'events': self.loaded_events
            }
            
            results['agent_analysis'] = self.agentic.orchestrate(
                environment,
                OrchestrationStrategy.NEURAL_GUIDED
            )
        
        self.analysis_results.append(results)
        return results
    
    def evaluate_evidence_chain(self, entity_ids: List[str],
                               relation_ids: List[str]) -> Dict[str, Any]:
        """Evaluate evidence chain for legal proceedings"""
        # Neural evaluation
        neural_eval = self.engine.evaluate_evidence_chain(entity_ids, relation_ids)
        
        # Tensor-logic evaluation
        for entity_id in entity_ids:
            entity_data = next(
                (e for e in self.loaded_entities 
                 if e.get('entity_id', e.get('id')) == entity_id),
                None
            )
            
            if entity_data:
                # Add legal facts to tensor-logic processor
                is_perpetrator = entity_id in [
                    e.get('perpetrators', []) 
                    for e in self.loaded_events
                ]
                
                if is_perpetrator:
                    self.tensor_logic.add_legal_fact(
                        entity_id,
                        LegalPredicate.IS_PERPETRATOR,
                        0.9,
                        entity_data.get('evidence', [])
                    )
        
        # Run forward chaining
        inferences = self.tensor_logic.forward_chain()
        
        return {
            'neural_evaluation': neural_eval,
            'tensor_logic_inferences': inferences,
            'entity_count': len(entity_ids),
            'relation_count': len(relation_ids)
        }
    
    def generate_case_summary(self) -> Dict[str, Any]:
        """Generate comprehensive case summary"""
        summary = {
            'timestamp': datetime.now().isoformat(),
            'data_summary': {
                'entities': len(self.loaded_entities),
                'relations': len(self.loaded_relations),
                'events': len(self.loaded_events)
            },
            'spatial_summary': {
                'nodes': len(self.spatial.nodes),
                'hyperedges': len(self.spatial.hyperedges),
                'components': len(self.spatial.find_connected_components())
            },
            'legal_summary': {
                'sections': len(self.corpus.sections),
                'violations': len(self.corpus.violations),
                'acts_covered': list(set(
                    s.act.value for s in self.corpus.sections.values()
                ))
            },
            'agent_summary': self.agentic.export_state(),
            'tensor_logic_summary': {
                'atoms': len(self.tensor_logic.atoms),
                'rules': len(self.tensor_logic.rules),
                'inferences': len(self.tensor_logic.inference_history)
            }
        }
        
        # Calculate overall thresholds
        criminal_events = [
            e for e in self.loaded_events
            if '95%' in e.get('burden_of_proof', '') or 
               'criminal' in e.get('burden_of_proof', '').lower()
        ]
        
        civil_events = [
            e for e in self.loaded_events
            if '50%' in e.get('burden_of_proof', '') or
               'civil' in e.get('burden_of_proof', '').lower()
        ]
        
        summary['threshold_summary'] = {
            'criminal_threshold_events': len(criminal_events),
            'civil_threshold_events': len(civil_events),
            'total_events': len(self.loaded_events)
        }
        
        # Calculate financial impact
        total_impact = sum(
            e.get('financial_impact', 0) 
            for e in self.loaded_events
            if isinstance(e.get('financial_impact'), (int, float))
        )
        
        summary['financial_summary'] = {
            'total_documented_impact': total_impact
        }
        
        return summary
    
    def export_framework_state(self, output_path: str) -> str:
        """Export complete framework state"""
        state = {
            'config': self.config,
            'engine_state': self.engine.export_state(),
            'spatial_topology': self.spatial.export_topology(),
            'agentic_state': self.agentic.export_state(),
            'tensor_logic_kb': self.tensor_logic.export_knowledge_base(),
            'legislative_corpus': self.corpus.export_corpus(),
            'case_summary': self.generate_case_summary(),
            'analysis_results': self.analysis_results
        }
        
        with open(output_path, 'w') as f:
            json.dump(state, f, indent=2, default=str)
        
        return output_path


def create_lexicog_framework(config: Optional[Dict[str, Any]] = None) -> LexiCogFramework:
    """Factory function to create LexiCog framework"""
    default_config = {
        'embedding_dim': 64,
        'spatial_dimensions': 3,
        'legal_threshold': 0.5,
        'criminal_threshold': 0.95
    }
    
    if config:
        default_config.update(config)
    
    return LexiCogFramework(default_config)

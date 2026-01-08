"""
LexiCog Engine: Core Neuro-Symbolic Computational Engine

Implements the tensor-logic computational engine inspired by NNetLogos,
adapted for legal entity-relation analysis and legislative corpus reasoning.
"""

import json
import numpy as np
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime


class ActivationFunction(Enum):
    """Activation functions inspired by NNetLogos"""
    RELU = "relu"
    SIGMOID = "sigmoid"
    TANH = "tanh"
    SOFTMAX = "softmax"
    LINEAR = "linear"


class ReasoningMode(Enum):
    """Symbolic reasoning modes"""
    MAX = "max"
    MIN = "min"
    AVG = "avg"
    CONSENSUS = "consensus"
    LEGAL_THRESHOLD = "legal_threshold"


@dataclass
class Layer:
    """Neural network layer (NNetLogos-inspired)"""
    input_size: int
    output_size: int
    activation: ActivationFunction
    weights: np.ndarray = field(default=None)
    biases: np.ndarray = field(default=None)
    
    def __post_init__(self):
        if self.weights is None:
            # He/Xavier initialization
            scale = np.sqrt(2.0 / self.input_size)
            self.weights = np.random.randn(self.output_size, self.input_size) * scale
        if self.biases is None:
            self.biases = np.zeros(self.output_size)
    
    def forward(self, inputs: np.ndarray) -> np.ndarray:
        """Forward propagation through layer"""
        output = np.dot(self.weights, inputs) + self.biases
        return self._apply_activation(output)
    
    def _apply_activation(self, x: np.ndarray) -> np.ndarray:
        """Apply activation function"""
        if self.activation == ActivationFunction.RELU:
            return np.maximum(0, x)
        elif self.activation == ActivationFunction.SIGMOID:
            return 1.0 / (1.0 + np.exp(-np.clip(x, -500, 500)))
        elif self.activation == ActivationFunction.TANH:
            return np.tanh(x)
        elif self.activation == ActivationFunction.SOFTMAX:
            exp_x = np.exp(x - np.max(x))
            return exp_x / exp_x.sum()
        else:  # LINEAR
            return x


@dataclass
class Network:
    """Neural network (NNetLogos-inspired)"""
    layers: List[Layer]
    
    def forward(self, inputs: np.ndarray) -> np.ndarray:
        """Forward propagation through network"""
        output = inputs
        for layer in self.layers:
            output = layer.forward(output)
        return output


@dataclass
class EntityEmbedding:
    """Entity embedding for neural-symbolic integration"""
    entity_id: str
    entity_type: str
    embedding: np.ndarray
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class RelationEmbedding:
    """Relation embedding for neural-symbolic integration"""
    relation_id: str
    relation_type: str
    source_id: str
    target_id: str
    embedding: np.ndarray
    metadata: Dict[str, Any] = field(default_factory=dict)


class LexiCogEngine:
    """
    Core LexiCog Neuro-Symbolic Engine
    
    Integrates:
    - Neural network layers (NNetLogos-inspired)
    - Symbolic reasoning over legal entities
    - Tensor operations for hypergraph analysis
    - Legislative corpus processing
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.networks: Dict[str, Network] = {}
        self.entity_embeddings: Dict[str, EntityEmbedding] = {}
        self.relation_embeddings: Dict[str, RelationEmbedding] = {}
        self.embedding_dim = self.config.get('embedding_dim', 64)
        self.legal_threshold = self.config.get('legal_threshold', 0.5)
        self.criminal_threshold = self.config.get('criminal_threshold', 0.95)
        
        # Initialize default networks
        self._init_default_networks()
    
    def _init_default_networks(self):
        """Initialize default neural networks for legal reasoning"""
        # Entity classifier network
        self.networks['entity_classifier'] = Network([
            Layer(self.embedding_dim, 32, ActivationFunction.RELU),
            Layer(32, 16, ActivationFunction.RELU),
            Layer(16, 5, ActivationFunction.SOFTMAX)  # 5 entity types
        ])
        
        # Relation strength network
        self.networks['relation_strength'] = Network([
            Layer(self.embedding_dim * 2, 64, ActivationFunction.RELU),
            Layer(64, 32, ActivationFunction.RELU),
            Layer(32, 1, ActivationFunction.SIGMOID)
        ])
        
        # Evidence confidence network
        self.networks['evidence_confidence'] = Network([
            Layer(self.embedding_dim, 32, ActivationFunction.RELU),
            Layer(32, 16, ActivationFunction.RELU),
            Layer(16, 2, ActivationFunction.SOFTMAX)  # [civil, criminal]
        ])
        
        # Legal reasoning network
        self.networks['legal_reasoning'] = Network([
            Layer(self.embedding_dim * 3, 128, ActivationFunction.RELU),
            Layer(128, 64, ActivationFunction.RELU),
            Layer(64, 32, ActivationFunction.RELU),
            Layer(32, 1, ActivationFunction.SIGMOID)
        ])
    
    def create_entity_embedding(self, entity: Dict[str, Any]) -> EntityEmbedding:
        """Create neural embedding for an entity"""
        entity_id = entity.get('entity_id', entity.get('id', 'unknown'))
        entity_type = entity.get('entity_type', entity.get('type', 'unknown'))
        
        # Generate embedding based on entity features
        features = self._extract_entity_features(entity)
        embedding = self._encode_features(features)
        
        entity_emb = EntityEmbedding(
            entity_id=entity_id,
            entity_type=entity_type,
            embedding=embedding,
            metadata=entity
        )
        self.entity_embeddings[entity_id] = entity_emb
        return entity_emb
    
    def create_relation_embedding(self, relation: Dict[str, Any]) -> RelationEmbedding:
        """Create neural embedding for a relation"""
        relation_id = relation.get('relation_id', relation.get('id', 'unknown'))
        relation_type = relation.get('relation_type', relation.get('type', 'unknown'))
        source_id = relation.get('source_id', relation.get('source', 'unknown'))
        target_id = relation.get('target_id', relation.get('target', 'unknown'))
        
        # Generate embedding based on relation features
        features = self._extract_relation_features(relation)
        embedding = self._encode_features(features)
        
        relation_emb = RelationEmbedding(
            relation_id=relation_id,
            relation_type=relation_type,
            source_id=source_id,
            target_id=target_id,
            embedding=embedding,
            metadata=relation
        )
        self.relation_embeddings[relation_id] = relation_emb
        return relation_emb
    
    def _extract_entity_features(self, entity: Dict[str, Any]) -> List[float]:
        """Extract numerical features from entity"""
        features = []
        
        # Type encoding
        type_map = {'person': 0.1, 'organization': 0.2, 'trust': 0.3, 
                    'platform': 0.4, 'domain': 0.5, 'unknown': 0.0}
        entity_type = entity.get('entity_type', entity.get('type', 'unknown')).lower()
        features.append(type_map.get(entity_type, 0.0))
        
        # Evidence strength
        evidence_map = {'conclusive': 1.0, 'strong': 0.8, 'moderate': 0.5, 
                       'weak': 0.2, 'none': 0.0}
        evidence = entity.get('evidence_strength', 'moderate').lower()
        features.append(evidence_map.get(evidence, 0.5))
        
        # Criminal threshold flag
        features.append(1.0 if entity.get('criminal_threshold', False) else 0.0)
        
        # Financial impact (normalized)
        financial = entity.get('financial_impact', 0)
        if isinstance(financial, str):
            financial = float(financial.replace('R', '').replace(',', '').strip() or 0)
        features.append(min(1.0, financial / 10000000))  # Normalize to 10M
        
        return features
    
    def _extract_relation_features(self, relation: Dict[str, Any]) -> List[float]:
        """Extract numerical features from relation"""
        features = []
        
        # Relation type encoding
        type_map = {
            'ownership': 0.1, 'directorship': 0.2, 'employment': 0.3,
            'financial': 0.4, 'conspiracy': 0.5, 'trust': 0.6,
            'family': 0.7, 'business': 0.8, 'unknown': 0.0
        }
        rel_type = relation.get('relation_type', relation.get('type', 'unknown')).lower()
        for key in type_map:
            if key in rel_type:
                features.append(type_map[key])
                break
        else:
            features.append(0.0)
        
        # Evidence strength
        evidence_map = {'conclusive': 1.0, 'strong': 0.8, 'moderate': 0.5, 
                       'weak': 0.2, 'none': 0.0}
        evidence = relation.get('evidence_strength', 'moderate').lower()
        features.append(evidence_map.get(evidence, 0.5))
        
        # Legal significance
        significance_map = {'high': 1.0, 'medium': 0.5, 'low': 0.2, 'none': 0.0}
        significance = relation.get('legal_significance', 'medium').lower()
        features.append(significance_map.get(significance, 0.5))
        
        return features
    
    def _encode_features(self, features: List[float]) -> np.ndarray:
        """Encode features into embedding vector"""
        # Pad or truncate to embedding dimension
        embedding = np.zeros(self.embedding_dim)
        for i, f in enumerate(features[:self.embedding_dim]):
            embedding[i] = f
        
        # Add random noise for diversity
        embedding += np.random.randn(self.embedding_dim) * 0.01
        
        # Normalize
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = embedding / norm
        
        return embedding
    
    def symbolic_reasoning(self, neural_output: np.ndarray, 
                          mode: ReasoningMode) -> float:
        """Apply symbolic reasoning over neural outputs (NNetLogos-inspired)"""
        if mode == ReasoningMode.MAX:
            return float(np.max(neural_output))
        elif mode == ReasoningMode.MIN:
            return float(np.min(neural_output))
        elif mode == ReasoningMode.AVG:
            return float(np.mean(neural_output))
        elif mode == ReasoningMode.CONSENSUS:
            # Consensus: majority above threshold
            return float(np.mean(neural_output > 0.5))
        elif mode == ReasoningMode.LEGAL_THRESHOLD:
            # Legal threshold reasoning
            civil = float(np.mean(neural_output > self.legal_threshold))
            criminal = float(np.mean(neural_output > self.criminal_threshold))
            return criminal if criminal > 0 else civil
        else:
            return float(np.mean(neural_output))
    
    def cognitive_state(self, inputs: List[np.ndarray]) -> np.ndarray:
        """Generate integrated cognitive state (NNetLogos-inspired)"""
        if not inputs:
            return np.zeros(self.embedding_dim)
        
        # Concatenate and process through attention mechanism
        combined = np.concatenate(inputs)
        
        # Simple attention: weighted average based on magnitude
        weights = np.abs(combined)
        weights = weights / (weights.sum() + 1e-8)
        
        # Reshape to embedding dimension
        state = np.zeros(self.embedding_dim)
        for i in range(min(len(combined), self.embedding_dim)):
            state[i] = combined[i] * weights[i]
        
        return state
    
    def evaluate_evidence_chain(self, entities: List[str], 
                               relations: List[str]) -> Dict[str, Any]:
        """Evaluate evidence chain for legal proceedings"""
        entity_embeddings = [self.entity_embeddings[e].embedding 
                           for e in entities if e in self.entity_embeddings]
        relation_embeddings = [self.relation_embeddings[r].embedding 
                              for r in relations if r in self.relation_embeddings]
        
        if not entity_embeddings:
            return {'confidence': 0.0, 'threshold': 'none', 'reasoning': 'No entities found'}
        
        # Generate cognitive state
        all_embeddings = entity_embeddings + relation_embeddings
        state = self.cognitive_state(all_embeddings)
        
        # Run through evidence confidence network
        confidence_output = self.networks['evidence_confidence'].forward(state)
        
        civil_confidence = float(confidence_output[0])
        criminal_confidence = float(confidence_output[1])
        
        # Determine threshold
        if criminal_confidence >= self.criminal_threshold:
            threshold = 'criminal_95%'
        elif civil_confidence >= self.legal_threshold:
            threshold = 'civil_50%'
        else:
            threshold = 'insufficient'
        
        return {
            'civil_confidence': civil_confidence,
            'criminal_confidence': criminal_confidence,
            'threshold': threshold,
            'cognitive_state': state.tolist(),
            'entity_count': len(entity_embeddings),
            'relation_count': len(relation_embeddings)
        }
    
    def analyze_entity_relations(self, entity_id: str) -> Dict[str, Any]:
        """Analyze entity and its relations"""
        if entity_id not in self.entity_embeddings:
            return {'error': f'Entity {entity_id} not found'}
        
        entity_emb = self.entity_embeddings[entity_id]
        
        # Find related relations
        related_relations = [
            r for r in self.relation_embeddings.values()
            if r.source_id == entity_id or r.target_id == entity_id
        ]
        
        # Classify entity
        classification = self.networks['entity_classifier'].forward(entity_emb.embedding)
        
        # Evaluate relation strengths
        relation_strengths = []
        for rel in related_relations:
            combined = np.concatenate([entity_emb.embedding, rel.embedding])
            strength = self.networks['relation_strength'].forward(combined)
            relation_strengths.append({
                'relation_id': rel.relation_id,
                'relation_type': rel.relation_type,
                'strength': float(strength[0])
            })
        
        return {
            'entity_id': entity_id,
            'entity_type': entity_emb.entity_type,
            'classification': classification.tolist(),
            'relations': relation_strengths,
            'embedding_norm': float(np.linalg.norm(entity_emb.embedding))
        }
    
    def tensor_multiply(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """Matrix multiplication (NNetLogos-inspired)"""
        return np.dot(a, b)
    
    def tensor_add(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """Element-wise addition (NNetLogos-inspired)"""
        return a + b
    
    def tensor_transpose(self, a: np.ndarray) -> np.ndarray:
        """Matrix transposition (NNetLogos-inspired)"""
        return a.T
    
    def load_entities(self, entities_data: List[Dict[str, Any]]) -> int:
        """Load entities from data"""
        count = 0
        for entity in entities_data:
            self.create_entity_embedding(entity)
            count += 1
        return count
    
    def load_relations(self, relations_data: List[Dict[str, Any]]) -> int:
        """Load relations from data"""
        count = 0
        for relation in relations_data:
            self.create_relation_embedding(relation)
            count += 1
        return count
    
    def export_state(self) -> Dict[str, Any]:
        """Export engine state"""
        return {
            'config': self.config,
            'entity_count': len(self.entity_embeddings),
            'relation_count': len(self.relation_embeddings),
            'networks': list(self.networks.keys()),
            'embedding_dim': self.embedding_dim,
            'legal_threshold': self.legal_threshold,
            'criminal_threshold': self.criminal_threshold,
            'timestamp': datetime.now().isoformat()
        }

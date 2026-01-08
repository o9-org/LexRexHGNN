"""
Tensor-Logic Processor: Neuro-Symbolic Integration

Implements tensor-based logical operations for combining neural
network outputs with symbolic legal reasoning.

Inspired by NNetLogos neuro-symbolic fabric architecture.
"""

import numpy as np
from typing import Dict, List, Any, Optional, Tuple, Callable
from dataclasses import dataclass, field
from enum import Enum
import json


class LogicalOperator(Enum):
    """Logical operators for symbolic reasoning"""
    AND = "and"
    OR = "or"
    NOT = "not"
    IMPLIES = "implies"
    IFF = "iff"
    XOR = "xor"


class LegalPredicate(Enum):
    """Legal predicates for reasoning"""
    IS_PERPETRATOR = "is_perpetrator"
    IS_VICTIM = "is_victim"
    HAS_EVIDENCE = "has_evidence"
    EXCEEDS_THRESHOLD = "exceeds_threshold"
    IS_RELATED_TO = "is_related_to"
    COMMITTED_OFFENSE = "committed_offense"
    HAS_MOTIVE = "has_motive"
    HAS_OPPORTUNITY = "has_opportunity"


@dataclass
class LogicalAtom:
    """Atomic logical proposition"""
    predicate: str
    arguments: List[str]
    truth_value: float  # Fuzzy truth value [0, 1]
    confidence: float = 1.0
    evidence: List[str] = field(default_factory=list)


@dataclass
class LogicalRule:
    """Logical rule for inference"""
    rule_id: str
    antecedent: List[LogicalAtom]
    consequent: LogicalAtom
    weight: float = 1.0
    description: str = ""


class TensorLogicProcessor:
    """
    Tensor-Logic Processor for Neuro-Symbolic Integration
    
    Implements:
    - Fuzzy logic operations on tensors
    - Symbolic rule application
    - Neural-symbolic integration
    - Legal reasoning inference
    """
    
    def __init__(self, embedding_dim: int = 64):
        self.embedding_dim = embedding_dim
        self.atoms: Dict[str, LogicalAtom] = {}
        self.rules: Dict[str, LogicalRule] = {}
        self.inference_history: List[Dict[str, Any]] = []
        
        # Neural components for tensor-logic operations
        self.logic_weights = np.random.randn(embedding_dim, embedding_dim) * 0.1
        self.integration_weights = np.random.randn(embedding_dim, 32) * 0.1
    
    # ==================== Tensor Operations ====================
    
    def tensor_and(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """Fuzzy AND operation (minimum)"""
        return np.minimum(a, b)
    
    def tensor_or(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """Fuzzy OR operation (maximum)"""
        return np.maximum(a, b)
    
    def tensor_not(self, a: np.ndarray) -> np.ndarray:
        """Fuzzy NOT operation (complement)"""
        return 1.0 - a
    
    def tensor_implies(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """Fuzzy implication (Gödel implication)"""
        return np.where(a <= b, 1.0, b)
    
    def tensor_iff(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """Fuzzy biconditional"""
        return 1.0 - np.abs(a - b)
    
    def tensor_xor(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """Fuzzy XOR operation"""
        return np.abs(a - b)
    
    def apply_operator(self, op: LogicalOperator, 
                      *operands: np.ndarray) -> np.ndarray:
        """Apply logical operator to tensor operands"""
        if op == LogicalOperator.AND:
            result = operands[0]
            for operand in operands[1:]:
                result = self.tensor_and(result, operand)
            return result
        elif op == LogicalOperator.OR:
            result = operands[0]
            for operand in operands[1:]:
                result = self.tensor_or(result, operand)
            return result
        elif op == LogicalOperator.NOT:
            return self.tensor_not(operands[0])
        elif op == LogicalOperator.IMPLIES:
            return self.tensor_implies(operands[0], operands[1])
        elif op == LogicalOperator.IFF:
            return self.tensor_iff(operands[0], operands[1])
        elif op == LogicalOperator.XOR:
            return self.tensor_xor(operands[0], operands[1])
        else:
            raise ValueError(f"Unknown operator: {op}")
    
    # ==================== Symbolic Operations ====================
    
    def add_atom(self, predicate: str, arguments: List[str],
                truth_value: float, confidence: float = 1.0,
                evidence: Optional[List[str]] = None) -> LogicalAtom:
        """Add a logical atom to the knowledge base"""
        atom_id = f"{predicate}({','.join(arguments)})"
        atom = LogicalAtom(
            predicate=predicate,
            arguments=arguments,
            truth_value=truth_value,
            confidence=confidence,
            evidence=evidence or []
        )
        self.atoms[atom_id] = atom
        return atom
    
    def add_rule(self, rule_id: str, antecedent: List[Dict[str, Any]],
                consequent: Dict[str, Any], weight: float = 1.0,
                description: str = "") -> LogicalRule:
        """Add a logical rule for inference"""
        ante_atoms = [
            LogicalAtom(
                predicate=a['predicate'],
                arguments=a['arguments'],
                truth_value=a.get('truth_value', 1.0),
                confidence=a.get('confidence', 1.0)
            )
            for a in antecedent
        ]
        
        cons_atom = LogicalAtom(
            predicate=consequent['predicate'],
            arguments=consequent['arguments'],
            truth_value=consequent.get('truth_value', 1.0),
            confidence=consequent.get('confidence', 1.0)
        )
        
        rule = LogicalRule(
            rule_id=rule_id,
            antecedent=ante_atoms,
            consequent=cons_atom,
            weight=weight,
            description=description
        )
        self.rules[rule_id] = rule
        return rule
    
    def query_atom(self, predicate: str, 
                   arguments: List[str]) -> Optional[LogicalAtom]:
        """Query for a specific atom"""
        atom_id = f"{predicate}({','.join(arguments)})"
        return self.atoms.get(atom_id)
    
    def evaluate_rule(self, rule: LogicalRule) -> Tuple[float, float]:
        """Evaluate a rule and return (truth_value, confidence)"""
        # Evaluate antecedent
        ante_values = []
        ante_confidences = []
        
        for ante_atom in rule.antecedent:
            atom = self.query_atom(ante_atom.predicate, ante_atom.arguments)
            if atom:
                ante_values.append(atom.truth_value)
                ante_confidences.append(atom.confidence)
            else:
                ante_values.append(0.0)
                ante_confidences.append(0.0)
        
        if not ante_values:
            return 0.0, 0.0
        
        # Fuzzy AND of antecedent
        ante_truth = min(ante_values)
        ante_confidence = min(ante_confidences)
        
        # Apply rule weight
        cons_truth = ante_truth * rule.weight
        cons_confidence = ante_confidence * rule.weight
        
        return cons_truth, cons_confidence
    
    def forward_chain(self, max_iterations: int = 10) -> List[Dict[str, Any]]:
        """Forward chaining inference"""
        inferences = []
        
        for _ in range(max_iterations):
            new_inferences = False
            
            for rule in self.rules.values():
                truth, confidence = self.evaluate_rule(rule)
                
                if truth > 0 and confidence > 0:
                    # Check if consequent already exists
                    cons = rule.consequent
                    existing = self.query_atom(cons.predicate, cons.arguments)
                    
                    if existing is None or existing.truth_value < truth:
                        # Add or update consequent
                        self.add_atom(
                            cons.predicate,
                            cons.arguments,
                            truth,
                            confidence,
                            evidence=[rule.rule_id]
                        )
                        
                        inferences.append({
                            'rule_id': rule.rule_id,
                            'consequent': f"{cons.predicate}({','.join(cons.arguments)})",
                            'truth_value': truth,
                            'confidence': confidence
                        })
                        new_inferences = True
            
            if not new_inferences:
                break
        
        self.inference_history.extend(inferences)
        return inferences
    
    # ==================== Neural-Symbolic Integration ====================
    
    def embed_atom(self, atom: LogicalAtom) -> np.ndarray:
        """Create neural embedding for logical atom"""
        embedding = np.zeros(self.embedding_dim)
        
        # Encode predicate
        predicate_hash = hash(atom.predicate) % self.embedding_dim
        embedding[predicate_hash] = atom.truth_value
        
        # Encode arguments
        for i, arg in enumerate(atom.arguments):
            arg_hash = (hash(arg) + i) % self.embedding_dim
            embedding[arg_hash] = atom.confidence
        
        # Add truth value influence
        embedding *= atom.truth_value
        
        # Normalize
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = embedding / norm
        
        return embedding
    
    def neural_inference(self, query_embedding: np.ndarray) -> np.ndarray:
        """Neural inference over embedded knowledge"""
        # Apply logic transformation
        transformed = np.tanh(np.dot(self.logic_weights, query_embedding))
        
        # Integrate with knowledge base
        kb_embedding = self._get_kb_embedding()
        integrated = self.tensor_and(transformed, kb_embedding)
        
        return integrated
    
    def _get_kb_embedding(self) -> np.ndarray:
        """Get aggregate embedding of knowledge base"""
        if not self.atoms:
            return np.zeros(self.embedding_dim)
        
        embeddings = [self.embed_atom(atom) for atom in self.atoms.values()]
        return np.mean(embeddings, axis=0)
    
    def hybrid_reasoning(self, neural_input: np.ndarray,
                        symbolic_query: Dict[str, Any]) -> Dict[str, Any]:
        """Combined neural-symbolic reasoning"""
        # Neural component
        neural_output = self.neural_inference(neural_input)
        
        # Symbolic component
        predicate = symbolic_query.get('predicate', '')
        arguments = symbolic_query.get('arguments', [])
        
        symbolic_atom = self.query_atom(predicate, arguments)
        symbolic_truth = symbolic_atom.truth_value if symbolic_atom else 0.0
        symbolic_confidence = symbolic_atom.confidence if symbolic_atom else 0.0
        
        # Integration: weighted combination
        neural_score = float(np.mean(neural_output))
        
        # Combine neural and symbolic
        integrated_truth = 0.6 * symbolic_truth + 0.4 * neural_score
        integrated_confidence = 0.6 * symbolic_confidence + 0.4 * (1.0 - np.std(neural_output))
        
        return {
            'query': symbolic_query,
            'neural_score': neural_score,
            'symbolic_truth': symbolic_truth,
            'symbolic_confidence': symbolic_confidence,
            'integrated_truth': integrated_truth,
            'integrated_confidence': integrated_confidence,
            'neural_output': neural_output.tolist()
        }
    
    # ==================== Legal Reasoning ====================
    
    def add_legal_fact(self, entity_id: str, predicate: LegalPredicate,
                      truth_value: float, evidence: List[str]) -> LogicalAtom:
        """Add a legal fact to the knowledge base"""
        return self.add_atom(
            predicate.value,
            [entity_id],
            truth_value,
            confidence=min(1.0, len(evidence) * 0.2),
            evidence=evidence
        )
    
    def add_legal_relation(self, entity1: str, entity2: str,
                          predicate: LegalPredicate, truth_value: float,
                          evidence: List[str]) -> LogicalAtom:
        """Add a legal relation between entities"""
        return self.add_atom(
            predicate.value,
            [entity1, entity2],
            truth_value,
            confidence=min(1.0, len(evidence) * 0.2),
            evidence=evidence
        )
    
    def evaluate_legal_case(self, perpetrator_id: str,
                           victim_id: str) -> Dict[str, Any]:
        """Evaluate legal case strength"""
        results = {
            'perpetrator': perpetrator_id,
            'victim': victim_id,
            'findings': []
        }
        
        # Check perpetrator status
        perp_atom = self.query_atom(LegalPredicate.IS_PERPETRATOR.value, [perpetrator_id])
        if perp_atom:
            results['findings'].append({
                'predicate': 'is_perpetrator',
                'truth': perp_atom.truth_value,
                'confidence': perp_atom.confidence,
                'evidence': perp_atom.evidence
            })
        
        # Check victim status
        victim_atom = self.query_atom(LegalPredicate.IS_VICTIM.value, [victim_id])
        if victim_atom:
            results['findings'].append({
                'predicate': 'is_victim',
                'truth': victim_atom.truth_value,
                'confidence': victim_atom.confidence,
                'evidence': victim_atom.evidence
            })
        
        # Check relation
        relation_atom = self.query_atom(
            LegalPredicate.IS_RELATED_TO.value, 
            [perpetrator_id, victim_id]
        )
        if relation_atom:
            results['findings'].append({
                'predicate': 'is_related_to',
                'truth': relation_atom.truth_value,
                'confidence': relation_atom.confidence,
                'evidence': relation_atom.evidence
            })
        
        # Check evidence threshold
        threshold_atom = self.query_atom(
            LegalPredicate.EXCEEDS_THRESHOLD.value,
            [perpetrator_id]
        )
        if threshold_atom:
            results['findings'].append({
                'predicate': 'exceeds_threshold',
                'truth': threshold_atom.truth_value,
                'confidence': threshold_atom.confidence,
                'evidence': threshold_atom.evidence
            })
        
        # Calculate overall case strength
        if results['findings']:
            truths = [f['truth'] for f in results['findings']]
            confidences = [f['confidence'] for f in results['findings']]
            
            results['case_strength'] = float(np.mean(truths))
            results['case_confidence'] = float(np.mean(confidences))
            
            # Determine threshold
            if results['case_strength'] >= 0.95 and results['case_confidence'] >= 0.8:
                results['threshold'] = 'criminal_95%'
            elif results['case_strength'] >= 0.5 and results['case_confidence'] >= 0.5:
                results['threshold'] = 'civil_50%'
            else:
                results['threshold'] = 'insufficient'
        else:
            results['case_strength'] = 0.0
            results['case_confidence'] = 0.0
            results['threshold'] = 'no_evidence'
        
        return results
    
    def export_knowledge_base(self) -> Dict[str, Any]:
        """Export knowledge base"""
        return {
            'atoms': [
                {
                    'predicate': a.predicate,
                    'arguments': a.arguments,
                    'truth_value': a.truth_value,
                    'confidence': a.confidence,
                    'evidence': a.evidence
                }
                for a in self.atoms.values()
            ],
            'rules': [
                {
                    'rule_id': r.rule_id,
                    'antecedent': [
                        {'predicate': a.predicate, 'arguments': a.arguments}
                        for a in r.antecedent
                    ],
                    'consequent': {
                        'predicate': r.consequent.predicate,
                        'arguments': r.consequent.arguments
                    },
                    'weight': r.weight,
                    'description': r.description
                }
                for r in self.rules.values()
            ],
            'inference_history': self.inference_history,
            'statistics': {
                'atom_count': len(self.atoms),
                'rule_count': len(self.rules),
                'inference_count': len(self.inference_history)
            }
        }

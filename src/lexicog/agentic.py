"""
Agentic Mode: Autonomous Legal Reasoning Agents

Implements autonomous agents for legal analysis, inspired by NNetLogos
LevelSpace orchestration and cognitive architecture patterns.
"""

import numpy as np
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import json


class AgentRole(Enum):
    """Agent roles in legal analysis"""
    INVESTIGATOR = "investigator"
    PROSECUTOR = "prosecutor"
    DEFENDER = "defender"
    ANALYST = "analyst"
    VALIDATOR = "validator"
    ORCHESTRATOR = "orchestrator"


class AgentState(Enum):
    """Agent execution states"""
    IDLE = "idle"
    PERCEIVING = "perceiving"
    REASONING = "reasoning"
    ACTING = "acting"
    LEARNING = "learning"
    COORDINATING = "coordinating"


class OrchestrationStrategy(Enum):
    """Orchestration strategies (NNetLogos-inspired)"""
    HIERARCHICAL = "hierarchical"
    PEER_TO_PEER = "peer_to_peer"
    NEURAL_GUIDED = "neural_guided"
    CONSENSUS = "consensus"


@dataclass
class AgentMemory:
    """Agent memory for temporal context"""
    observations: List[Dict[str, Any]] = field(default_factory=list)
    actions: List[Dict[str, Any]] = field(default_factory=list)
    beliefs: Dict[str, float] = field(default_factory=dict)
    goals: List[str] = field(default_factory=list)
    max_memory: int = 100
    
    def add_observation(self, observation: Dict[str, Any]) -> None:
        """Add observation to memory"""
        self.observations.append({
            **observation,
            'timestamp': datetime.now().isoformat()
        })
        if len(self.observations) > self.max_memory:
            self.observations.pop(0)
    
    def add_action(self, action: Dict[str, Any]) -> None:
        """Add action to memory"""
        self.actions.append({
            **action,
            'timestamp': datetime.now().isoformat()
        })
        if len(self.actions) > self.max_memory:
            self.actions.pop(0)
    
    def update_belief(self, key: str, value: float) -> None:
        """Update belief state"""
        self.beliefs[key] = value
    
    def get_recent_observations(self, n: int = 10) -> List[Dict[str, Any]]:
        """Get recent observations"""
        return self.observations[-n:]
    
    def get_recent_actions(self, n: int = 10) -> List[Dict[str, Any]]:
        """Get recent actions"""
        return self.actions[-n:]


@dataclass
class LegalAgent:
    """
    Autonomous Legal Reasoning Agent
    
    Implements perception-reasoning-action cycle with
    neural network guidance (NNetLogos-inspired).
    """
    agent_id: str
    role: AgentRole
    state: AgentState = AgentState.IDLE
    memory: AgentMemory = field(default_factory=AgentMemory)
    embedding: np.ndarray = field(default_factory=lambda: np.random.randn(64))
    perception_weights: np.ndarray = field(default_factory=lambda: np.random.randn(64, 32))
    reasoning_weights: np.ndarray = field(default_factory=lambda: np.random.randn(32, 16))
    action_weights: np.ndarray = field(default_factory=lambda: np.random.randn(16, 8))
    learning_rate: float = 0.01
    confidence_threshold: float = 0.5
    
    def perceive(self, environment: Dict[str, Any]) -> np.ndarray:
        """Perception phase: process environment input"""
        self.state = AgentState.PERCEIVING
        
        # Extract features from environment
        features = self._extract_features(environment)
        
        # Neural perception processing
        perception = np.tanh(np.dot(self.perception_weights.T, features))
        
        # Store observation
        self.memory.add_observation({
            'environment': environment,
            'perception': perception.tolist()
        })
        
        return perception
    
    def reason(self, perception: np.ndarray) -> np.ndarray:
        """Reasoning phase: process perception into decisions"""
        self.state = AgentState.REASONING
        
        # Neural reasoning processing
        reasoning = np.tanh(np.dot(self.reasoning_weights.T, perception))
        
        # Update beliefs based on reasoning
        for i, value in enumerate(reasoning):
            self.memory.update_belief(f'belief_{i}', float(value))
        
        return reasoning
    
    def act(self, reasoning: np.ndarray) -> Dict[str, Any]:
        """Action phase: generate action from reasoning"""
        self.state = AgentState.ACTING
        
        # Neural action selection
        action_probs = self._softmax(np.dot(self.action_weights.T, reasoning))
        
        # Select action based on probabilities
        action_idx = np.argmax(action_probs)
        confidence = float(action_probs[action_idx])
        
        action = {
            'action_type': self._get_action_type(action_idx),
            'confidence': confidence,
            'probabilities': action_probs.tolist(),
            'agent_id': self.agent_id,
            'role': self.role.value
        }
        
        # Store action
        self.memory.add_action(action)
        
        return action
    
    def learn(self, feedback: float) -> None:
        """Learning phase: update weights based on feedback"""
        self.state = AgentState.LEARNING
        
        # Simple gradient update based on feedback
        noise = np.random.randn(*self.perception_weights.shape) * 0.01
        self.perception_weights += self.learning_rate * feedback * noise
        
        noise = np.random.randn(*self.reasoning_weights.shape) * 0.01
        self.reasoning_weights += self.learning_rate * feedback * noise
        
        noise = np.random.randn(*self.action_weights.shape) * 0.01
        self.action_weights += self.learning_rate * feedback * noise
    
    def step(self, environment: Dict[str, Any]) -> Dict[str, Any]:
        """Execute one perception-reasoning-action cycle"""
        perception = self.perceive(environment)
        reasoning = self.reason(perception)
        action = self.act(reasoning)
        
        self.state = AgentState.IDLE
        return action
    
    def _extract_features(self, environment: Dict[str, Any]) -> np.ndarray:
        """Extract numerical features from environment"""
        features = np.zeros(64)
        
        # Entity count
        features[0] = len(environment.get('entities', [])) / 100
        
        # Relation count
        features[1] = len(environment.get('relations', [])) / 100
        
        # Evidence strength
        evidence_map = {'conclusive': 1.0, 'strong': 0.8, 'moderate': 0.5, 'weak': 0.2}
        evidence = environment.get('evidence_strength', 'moderate')
        features[2] = evidence_map.get(evidence, 0.5)
        
        # Financial impact
        financial = environment.get('financial_impact', 0)
        features[3] = min(1.0, financial / 10000000)
        
        # Criminal threshold
        features[4] = 1.0 if environment.get('criminal_threshold', False) else 0.0
        
        # Add embedding influence
        features[5:69] = self.embedding[:64] * 0.1
        
        return features
    
    def _softmax(self, x: np.ndarray) -> np.ndarray:
        """Softmax activation"""
        exp_x = np.exp(x - np.max(x))
        return exp_x / exp_x.sum()
    
    def _get_action_type(self, idx: int) -> str:
        """Map action index to action type"""
        actions = [
            'investigate_entity',
            'analyze_relation',
            'evaluate_evidence',
            'request_information',
            'file_complaint',
            'coordinate_agents',
            'report_findings',
            'wait'
        ]
        return actions[idx % len(actions)]


class AgenticMode:
    """
    Agentic Mode: Multi-Agent Legal Analysis System
    
    Implements:
    - Autonomous agent creation and management
    - Multi-agent coordination (NNetLogos LevelSpace-inspired)
    - Orchestration strategies
    - Collective intelligence
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.agents: Dict[str, LegalAgent] = {}
        self.orchestration_strategy = OrchestrationStrategy.NEURAL_GUIDED
        self.coordination_history: List[Dict[str, Any]] = []
        self.global_state: Dict[str, Any] = {}
    
    def create_agent(self, agent_id: str, role: AgentRole) -> LegalAgent:
        """Create a new legal agent"""
        agent = LegalAgent(agent_id=agent_id, role=role)
        self.agents[agent_id] = agent
        return agent
    
    def create_agent_team(self, team_config: Dict[str, int]) -> List[LegalAgent]:
        """Create a team of agents with specified roles"""
        agents = []
        for role_name, count in team_config.items():
            role = AgentRole[role_name.upper()]
            for i in range(count):
                agent_id = f"{role_name}_{i+1}"
                agent = self.create_agent(agent_id, role)
                agents.append(agent)
        return agents
    
    def orchestrate(self, environment: Dict[str, Any],
                   strategy: Optional[OrchestrationStrategy] = None) -> Dict[str, Any]:
        """Orchestrate agent actions (NNetLogos-inspired)"""
        strategy = strategy or self.orchestration_strategy
        
        if strategy == OrchestrationStrategy.HIERARCHICAL:
            return self._hierarchical_orchestration(environment)
        elif strategy == OrchestrationStrategy.PEER_TO_PEER:
            return self._peer_to_peer_orchestration(environment)
        elif strategy == OrchestrationStrategy.NEURAL_GUIDED:
            return self._neural_guided_orchestration(environment)
        elif strategy == OrchestrationStrategy.CONSENSUS:
            return self._consensus_orchestration(environment)
        else:
            return self._neural_guided_orchestration(environment)
    
    def _hierarchical_orchestration(self, environment: Dict[str, Any]) -> Dict[str, Any]:
        """Hierarchical orchestration: orchestrator directs other agents"""
        results = {'strategy': 'hierarchical', 'actions': []}
        
        # Find orchestrator
        orchestrators = [a for a in self.agents.values() 
                        if a.role == AgentRole.ORCHESTRATOR]
        
        if orchestrators:
            orchestrator = orchestrators[0]
            orchestrator_action = orchestrator.step(environment)
            results['orchestrator_action'] = orchestrator_action
            
            # Direct other agents based on orchestrator decision
            for agent in self.agents.values():
                if agent.role != AgentRole.ORCHESTRATOR:
                    agent_env = {**environment, 
                                'directive': orchestrator_action['action_type']}
                    action = agent.step(agent_env)
                    results['actions'].append(action)
        else:
            # No orchestrator, run all agents independently
            for agent in self.agents.values():
                action = agent.step(environment)
                results['actions'].append(action)
        
        self._record_coordination(results)
        return results
    
    def _peer_to_peer_orchestration(self, environment: Dict[str, Any]) -> Dict[str, Any]:
        """Peer-to-peer orchestration: agents coordinate directly"""
        results = {'strategy': 'peer_to_peer', 'actions': [], 'communications': []}
        
        # Each agent acts and shares state
        agent_states = {}
        for agent in self.agents.values():
            action = agent.step(environment)
            results['actions'].append(action)
            agent_states[agent.agent_id] = {
                'action': action,
                'beliefs': agent.memory.beliefs.copy()
            }
        
        # Agents communicate and potentially revise
        for agent in self.agents.values():
            # Share beliefs with neighbors
            other_beliefs = [s['beliefs'] for aid, s in agent_states.items() 
                           if aid != agent.agent_id]
            if other_beliefs:
                # Average beliefs from peers
                for key in agent.memory.beliefs:
                    peer_values = [b.get(key, 0) for b in other_beliefs]
                    if peer_values:
                        peer_avg = sum(peer_values) / len(peer_values)
                        # Blend with own belief
                        agent.memory.update_belief(
                            key, 
                            0.7 * agent.memory.beliefs[key] + 0.3 * peer_avg
                        )
        
        results['agent_states'] = agent_states
        self._record_coordination(results)
        return results
    
    def _neural_guided_orchestration(self, environment: Dict[str, Any]) -> Dict[str, Any]:
        """Neural-guided orchestration: neural network decides coordination"""
        results = {'strategy': 'neural_guided', 'actions': [], 'neural_decisions': []}
        
        # Collect agent embeddings
        embeddings = np.array([a.embedding for a in self.agents.values()])
        
        # Neural coordination decision
        if len(embeddings) > 0:
            # Compute attention weights
            attention = self._compute_attention(embeddings)
            
            # Weight agent actions by attention
            for i, agent in enumerate(self.agents.values()):
                # Modify environment based on attention
                weighted_env = {
                    **environment,
                    'attention_weight': float(attention[i]),
                    'global_context': self.global_state
                }
                action = agent.step(weighted_env)
                action['attention_weight'] = float(attention[i])
                results['actions'].append(action)
                results['neural_decisions'].append({
                    'agent_id': agent.agent_id,
                    'attention': float(attention[i])
                })
        
        self._record_coordination(results)
        return results
    
    def _consensus_orchestration(self, environment: Dict[str, Any]) -> Dict[str, Any]:
        """Consensus orchestration: agents vote on actions"""
        results = {'strategy': 'consensus', 'actions': [], 'votes': {}}
        
        # Collect votes from all agents
        action_votes = {}
        for agent in self.agents.values():
            action = agent.step(environment)
            results['actions'].append(action)
            
            action_type = action['action_type']
            if action_type not in action_votes:
                action_votes[action_type] = []
            action_votes[action_type].append({
                'agent_id': agent.agent_id,
                'confidence': action['confidence']
            })
        
        # Determine consensus
        consensus_action = max(action_votes.keys(), 
                              key=lambda k: sum(v['confidence'] for v in action_votes[k]))
        
        results['votes'] = action_votes
        results['consensus_action'] = consensus_action
        results['consensus_confidence'] = sum(
            v['confidence'] for v in action_votes[consensus_action]
        ) / len(action_votes[consensus_action])
        
        self._record_coordination(results)
        return results
    
    def _compute_attention(self, embeddings: np.ndarray) -> np.ndarray:
        """Compute attention weights for agents"""
        # Simple self-attention mechanism
        scores = np.dot(embeddings, embeddings.T)
        scores = scores / np.sqrt(embeddings.shape[1])
        attention = self._softmax(scores.mean(axis=1))
        return attention
    
    def _softmax(self, x: np.ndarray) -> np.ndarray:
        """Softmax activation"""
        exp_x = np.exp(x - np.max(x))
        return exp_x / exp_x.sum()
    
    def _record_coordination(self, results: Dict[str, Any]) -> None:
        """Record coordination event"""
        self.coordination_history.append({
            **results,
            'timestamp': datetime.now().isoformat()
        })
    
    def broadcast_state(self, state: Dict[str, Any]) -> None:
        """Broadcast state to all agents (NNetLogos neural-broadcast)"""
        self.global_state.update(state)
        
        # Update agent beliefs based on broadcast
        for agent in self.agents.values():
            for key, value in state.items():
                if isinstance(value, (int, float)):
                    agent.memory.update_belief(f'global_{key}', float(value))
    
    def collective_learning(self, feedback: float) -> None:
        """Apply collective learning to all agents"""
        for agent in self.agents.values():
            agent.learn(feedback)
    
    def get_collective_beliefs(self) -> Dict[str, float]:
        """Get aggregated beliefs from all agents"""
        all_beliefs = {}
        
        for agent in self.agents.values():
            for key, value in agent.memory.beliefs.items():
                if key not in all_beliefs:
                    all_beliefs[key] = []
                all_beliefs[key].append(value)
        
        # Average beliefs
        return {k: sum(v) / len(v) for k, v in all_beliefs.items()}
    
    def export_state(self) -> Dict[str, Any]:
        """Export agentic mode state"""
        return {
            'agents': [
                {
                    'agent_id': a.agent_id,
                    'role': a.role.value,
                    'state': a.state.value,
                    'beliefs': a.memory.beliefs,
                    'observation_count': len(a.memory.observations),
                    'action_count': len(a.memory.actions)
                }
                for a in self.agents.values()
            ],
            'orchestration_strategy': self.orchestration_strategy.value,
            'global_state': self.global_state,
            'coordination_history_count': len(self.coordination_history)
        }

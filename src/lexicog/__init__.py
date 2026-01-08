"""
LexiCog: Neuro-Symbolic Tensor-Logic Computational Engine

Integrates NNetLogos neuro-symbolic fabric with the Lex framework
for legal entity-relation analysis and legislative corpus reasoning.

Architecture:
- Spatial Mode: Hypergraph-based entity-relation topology
- Agentic Mode: Autonomous legal reasoning agents
- Tensor-Logic: NNetLogos-inspired neural-symbolic integration
"""

from .engine import LexiCogEngine
from .spatial import SpatialMode
from .agentic import AgenticMode
from .tensor_logic import TensorLogicProcessor

__all__ = [
    'LexiCogEngine',
    'SpatialMode', 
    'AgenticMode',
    'TensorLogicProcessor'
]

__version__ = '1.0.0'

"""
LexRexHGNN Hypergraph Module

Multi-repository hypergraph construction for legal case analysis.
"""

from .constructor import (
    MultiRepoHypergraphConstructor,
    RepositoryConfig,
    HypergraphNode,
    HypergraphEdge
)

__all__ = [
    'MultiRepoHypergraphConstructor',
    'RepositoryConfig',
    'HypergraphNode',
    'HypergraphEdge'
]

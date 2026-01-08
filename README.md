# LexRexHGNN - Legal Hypergraph Neural Network

**Version:** 1.1.0  
**Date:** January 8, 2026  
**Organization:** o9-org

## Overview

LexRexHGNN is a Multi-Repository Hypergraph Integration framework designed for legal case analysis and evidence management. It provides ecosystem-wide analysis, cross-repository relationship detection, and unified insights across multiple related legal repositories.

The framework now includes the **LexiCog** neuro-symbolic engine, integrating NNetLogos tensor-logic primitives for advanced legal reasoning.

## Integrated Repositories

| Repository | Focus | Status |
|------------|-------|--------|
| **cogpy/ad-res-j7** | Extended evidence repository (496+ files) | ✅ Integrated |
| **cogpy/revstream1** | Revenue Stream Hijacking case data models | ✅ Integrated |
| **o9nn/NNetLogos** | Neuro-symbolic tensor-logic engine | ✅ Integrated |
| **o9-org/LexRexHGNN** | Hypergraph integration framework | ✅ Active |

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    LexRexHGNN Framework                      │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │  LexiCog    │  │   Spatial   │  │      Agentic        │  │
│  │   Engine    │  │    Mode     │  │       Mode          │  │
│  │             │  │             │  │                     │  │
│  │ • Neural    │  │ • Hypergraph│  │ • Autonomous Agents │  │
│  │   Networks  │  │   Topology  │  │ • Orchestration     │  │
│  │ • Symbolic  │  │ • Spatial   │  │ • Collective        │  │
│  │   Reasoning │  │   Clustering│  │   Intelligence      │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────────┐  ┌─────────────────────────────┐   │
│  │   Tensor-Logic      │  │    Legislative Corpus       │   │
│  │    Processor        │  │                             │   │
│  │                     │  │ • Companies Act 71/2008     │   │
│  │ • Fuzzy Logic Ops   │  │ • POPIA 4/2013              │   │
│  │ • Neural-Symbolic   │  │ • Income Tax Act 58/1962   │   │
│  │   Integration       │  │ • VAT Act 89/1991          │   │
│  │ • Legal Inference   │  │ • Trust Property Control   │   │
│  └─────────────────────┘  └─────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Key Features

### 1. Multi-Repository Hypergraph Construction
- **Entity Resolution**: Unified entity mapping across repositories
- **Relation Mapping**: Cross-repository relationship detection
- **Event Correlation**: Timeline event synchronization
- **Evidence Linking**: Direct evidence file references

### 2. LexiCog Neuro-Symbolic Engine (NEW)
- **Neural Networks**: NNetLogos-inspired layer/network architecture
- **Symbolic Reasoning**: Fuzzy logic operations (AND, OR, IMPLIES)
- **Tensor-Logic**: Combined neural-symbolic inference
- **Legal Predicates**: IS_PERPETRATOR, HAS_EVIDENCE, EXCEEDS_THRESHOLD

### 3. Spatial Mode
- **Hypergraph Topology**: Multi-way entity relations
- **Spectral Clustering**: Automatic entity grouping
- **Centrality Analysis**: Key actor identification
- **Force-Directed Layout**: Visual relationship mapping

### 4. Agentic Mode
- **Autonomous Agents**: Investigator, Prosecutor, Analyst, Validator
- **Orchestration**: Hierarchical, Peer-to-Peer, Neural-Guided, Consensus
- **Collective Learning**: Shared belief propagation
- **Multi-Agent Coordination**: LevelSpace-inspired orchestration

### 5. Legal Case Analysis
- **Burden of Proof Tracking**: Civil (50%) and Criminal (95%) thresholds
- **Evidence Strength Assessment**: Conclusive, Strong, Moderate ratings
- **Timeline Visualization**: Chronological event mapping
- **Conspiracy Network Analysis**: Actor relationship graphs

### 6. Filing Generation
- **CIPC Companies Act Complaints**: Director misconduct documentation
- **POPIA Criminal Complaints**: Personal information breach reports
- **NPA Tax Fraud Reports**: Revenue diversion evidence packages
- **Commercial Crime Submissions**: Comprehensive case files

## Repository Structure

```
LexRexHGNN/
├── src/
│   ├── hypergraph/         # Hypergraph construction modules
│   ├── integration/        # Multi-repo integration logic
│   └── lexicog/            # LexiCog neuro-symbolic engine
│       ├── engine.py       # Neural-symbolic core
│       ├── spatial.py      # Hypergraph spatial mode
│       ├── agentic.py      # Autonomous agents
│       ├── tensor_logic.py # Tensor-logic processor
│       ├── legislative.py  # Legislative corpus
│       └── integration.py  # Framework integration
├── lex/                    # Lex framework (from ad-res-j7)
│   ├── hypergraph/
│   ├── lv1/
│   └── *.scm               # Scheme entity-relation models
├── nnetlogos/              # NNetLogos extension
│   ├── src/main/
│   ├── example-models/
│   └── ARCHITECTURE.md
├── data/
│   ├── entities/           # Unified entity models
│   ├── relations/          # Cross-repo relations
│   ├── events/             # Synchronized events
│   └── timelines/          # Consolidated timelines
├── docs/                   # Documentation and reports
├── config/                 # Repository configurations
├── scripts/                # Automation scripts
└── tests/                  # Test suites
```

## Case Reference

**Primary Case:** 2025-137857 - Revenue Stream Hijacking  
**Total Documented Losses:** R10,269,727.90  
**Criminal Threshold Events:** 46 (95%+ burden of proof)  
**Civil Threshold Events:** 31 (50%+ burden of proof)

## Data Model Versions

| Model | Version | Last Updated |
|-------|---------|--------------|
| Entities | v23.0 | 2026-01-06 |
| Relations | v18.1 | 2026-01-05 |
| Events | v21.1 | 2026-01-06 |
| Timeline | v19.0 | 2026-01-06 |
| LexiCog | v1.0.0 | 2026-01-08 |

## Usage

### LexiCog Framework (NEW)

```python
from src.lexicog import create_lexicog_framework

# Create framework
framework = create_lexicog_framework({
    'embedding_dim': 64,
    'criminal_threshold': 0.95
})

# Load data models
counts = framework.load_data_models(
    'data/entities.json',
    'data/relations.json',
    'data/events.json'
)

# Create agent team
agents = framework.create_agent_team()

# Analyze entity
results = framework.analyze_entity('PERSON_001')

# Generate case summary
summary = framework.generate_case_summary()

# Export state
framework.export_framework_state('output/framework_state.json')
```

### Basic Hypergraph Construction

```python
from src.hypergraph import MultiRepoHypergraphConstructor

constructor = MultiRepoHypergraphConstructor()
hypergraph = constructor.construct(
    repositories=['cogpy/ad-res-j7', 'cogpy/revstream1']
)
constructor.save('unified_hypergraph.json')
```

### Tensor-Logic Reasoning

```python
from src.lexicog import TensorLogicProcessor, LegalPredicate

processor = TensorLogicProcessor()

# Add legal facts
processor.add_legal_fact('PERSON_001', LegalPredicate.IS_PERPETRATOR, 0.9, ['JF01'])
processor.add_legal_fact('PERSON_001', LegalPredicate.HAS_EVIDENCE, 0.95, ['JF01', 'JF02'])

# Add inference rule
processor.add_rule(
    'perpetrator_with_evidence',
    [
        {'predicate': 'is_perpetrator', 'arguments': ['X']},
        {'predicate': 'has_evidence', 'arguments': ['X']}
    ],
    {'predicate': 'exceeds_threshold', 'arguments': ['X']},
    weight=0.9,
    description='Perpetrator with evidence exceeds criminal threshold'
)

# Run forward chaining
inferences = processor.forward_chain()

# Evaluate case
case_eval = processor.evaluate_legal_case('PERSON_001', 'PERSON_005')
```

### Spatial Mode Analysis

```python
from src.lexicog import SpatialMode

spatial = SpatialMode(dimensions=3, embedding_dim=64)

# Load from entity-relation data
spatial.load_from_entities_relations(entities, relations)

# Compute analysis
centrality = spatial.compute_centrality()
clusters = spatial.spatial_clustering(n_clusters=5)
components = spatial.find_connected_components()

# Export topology
topology = spatial.export_topology()
```

### Agentic Mode Orchestration

```python
from src.lexicog import AgenticMode, OrchestrationStrategy

agentic = AgenticMode()

# Create agent team
agents = agentic.create_agent_team({
    'investigator': 2,
    'prosecutor': 1,
    'analyst': 2,
    'validator': 1,
    'orchestrator': 1
})

# Orchestrate analysis
results = agentic.orchestrate(
    environment={'entities': entities, 'events': events},
    strategy=OrchestrationStrategy.NEURAL_GUIDED
)

# Collective learning
agentic.collective_learning(feedback=0.8)
```

## NNetLogos Integration

| NNetLogos Primitive | LexiCog Implementation |
|---------------------|------------------------|
| `create-layer` | `Layer` class |
| `create-network` | `Network` class |
| `forward` | `Network.forward()` |
| `symbolic-reasoning` | `symbolic_reasoning()` |
| `cognitive-state` | `cognitive_state()` |
| `orchestrate-models` | `AgenticMode.orchestrate()` |
| `tensor-multiply` | `tensor_multiply()` |

## Integration with Existing Systems

### HyperGraphQL API

```graphql
query {
  crossRepoNodes(type: ENTITY) {
    name
    repositories
    evidenceStrength
    criminalThreshold
  }
}
```

### Database Synchronization

The framework supports synchronization with:
- Supabase (PostgreSQL)
- Neon (Serverless PostgreSQL)

## Related Documentation

- [Multi-Repository Hypergraph Integration](docs/MULTI_REPO_HYPERGRAPH_INTEGRATION.md)
- [NNetLogos Architecture](nnetlogos/ARCHITECTURE.md)
- [Evidence Index](https://cogpy.github.io/revstream1/evidence-index-enhanced.html)
- [Timeline Visualization](https://cogpy.github.io/revstream1/timeline.html)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## License

MIT License - See LICENSE file for details.

---

**Last Updated:** January 8, 2026  
**Status:** ✅ Production Ready

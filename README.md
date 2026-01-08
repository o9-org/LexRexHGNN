# LexRexHGNN - Legal Hypergraph Neural Network

**Version:** 1.0.0  
**Date:** January 8, 2026  
**Organization:** o9-org

## Overview

LexRexHGNN is a Multi-Repository Hypergraph Integration framework designed for legal case analysis and evidence management. It provides ecosystem-wide analysis, cross-repository relationship detection, and unified insights across multiple related legal repositories.

## Integrated Repositories

| Repository | Focus | Status |
|------------|-------|--------|
| **cogpy/ad-res-j7** | Extended evidence repository (496+ files) | ✅ Integrated |
| **cogpy/revstream1** | Revenue Stream Hijacking case data models | ✅ Integrated |
| **o9-org/LexRexHGNN** | Hypergraph integration framework | ✅ Active |

## Key Features

### 1. Multi-Repository Hypergraph Construction
- **Entity Resolution**: Unified entity mapping across repositories
- **Relation Mapping**: Cross-repository relationship detection
- **Event Correlation**: Timeline event synchronization
- **Evidence Linking**: Direct evidence file references

### 2. Legal Case Analysis
- **Burden of Proof Tracking**: Civil (50%) and Criminal (95%) thresholds
- **Evidence Strength Assessment**: Conclusive, Strong, Moderate ratings
- **Timeline Visualization**: Chronological event mapping
- **Conspiracy Network Analysis**: Actor relationship graphs

### 3. Filing Generation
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
│   ├── analysis/           # Legal analysis engines
│   └── api/                # HyperGraphQL API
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

## Usage

### Basic Hypergraph Construction

```python
from src.hypergraph import MultiRepoHypergraphConstructor

constructor = MultiRepoHypergraphConstructor()
hypergraph = constructor.construct(
    repositories=['cogpy/ad-res-j7', 'cogpy/revstream1']
)
constructor.save('unified_hypergraph.json')
```

### Cross-Repository Analysis

```python
from src.analysis import CrossRepoAnalyzer

analyzer = CrossRepoAnalyzer(hypergraph)
shared_entities = analyzer.find_shared_entities()
cross_repo_relations = analyzer.detect_cross_relations()
```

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

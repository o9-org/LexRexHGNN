#!/usr/bin/env python3
"""
Lex Python Loader

Loads parsed lex framework principles and rules for integration with
the legal attention engine (legal_attention_engine.py).

Provides:
- Level 1 first-order principles as Norm objects
- Jurisdiction-specific rules as specialized norms
- Cross-reference mapping for attention mechanism
- Domain-based filtering for relevant legal principles

Usage:
    from lex_python_loader import LexLoader
    
    loader = LexLoader()
    principles = loader.get_level1_principles()
    rules = loader.get_rules_by_domain('civil')
    norms = loader.to_legal_norms()
"""

import json
from pathlib import Path
from typing import List, Dict, Set, Optional, Any
from dataclasses import dataclass, field
from collections import defaultdict


@dataclass
class LegalPrinciple:
    """Represents a Level 1 first-order legal principle"""
    id: str
    name: str
    description: str
    domains: List[str]
    confidence: float
    provenance: str
    related_principles: List[str] = field(default_factory=list)
    inference_type: str = 'deductive'
    application_context: str = ''
    
    def to_norm(self):
        """Convert to Norm format for legal attention engine"""
        return {
            'id': self.id,
            'norm_type': 'principle',
            'description': self.description,
            'conditions': {
                'domains': self.domains,
                'inference_type': self.inference_type
            },
            'consequences': {
                'principle': self.name,
                'application': self.application_context
            },
            'priority': self.confidence,
            'metadata': {
                'provenance': self.provenance,
                'related': self.related_principles
            }
        }


@dataclass  
class JurisdictionRule:
    """Represents a jurisdiction-specific legal rule"""
    id: str
    name: str
    description: str
    domain: str
    jurisdiction: str
    confidence: float
    cross_references: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_norm(self):
        """Convert to Norm format for legal attention engine"""
        return {
            'id': self.id,
            'norm_type': 'rule',
            'description': self.description,
            'conditions': {
                'domain': self.domain,
                'jurisdiction': self.jurisdiction,
                'cross_refs': self.cross_references
            },
            'consequences': {
                'rule': self.name,
                'metadata': self.metadata
            },
            'priority': self.confidence,
            'metadata': self.metadata
        }


class LexLoader:
    """Loader for lex framework data"""
    
    def __init__(self, lex_path: Optional[Path] = None):
        """
        Initialize loader
        
        Args:
            lex_path: Path to lex directory (default: auto-detect)
        """
        if lex_path is None:
            # Auto-detect lex directory
            current = Path(__file__).parent
            lex_path = current
        
        self.lex_path = Path(lex_path)
        self.parsed_file = self.lex_path / 'lex-framework-parsed.json'
        
        self.principles: Dict[str, LegalPrinciple] = {}
        self.rules: Dict[str, JurisdictionRule] = {}
        self.relationships: List[Dict] = []
        self.domains: Set[str] = set()
        
        self._loaded = False
    
    def load(self, force_reload: bool = False) -> None:
        """Load lex framework data from parsed JSON"""
        if self._loaded and not force_reload:
            return
        
        if not self.parsed_file.exists():
            raise FileNotFoundError(
                f"Parsed lex file not found: {self.parsed_file}\n"
                f"Run: node lex/lex-scheme-parser.js"
            )
        
        print(f"📖 Loading lex framework from {self.parsed_file.name}")
        
        with open(self.parsed_file, 'r') as f:
            data = json.load(f)
        
        # Load principles
        for p_data in data.get('principles', []):
            principle = LegalPrinciple(
                id=p_data['id'],
                name=p_data['name'],
                description=p_data.get('description', ''),
                domains=p_data.get('domains', []),
                confidence=p_data.get('confidence', 1.0),
                provenance=p_data.get('provenance', ''),
                related_principles=p_data.get('relatedPrinciples', []),
                inference_type=p_data.get('inferenceType', 'deductive'),
                application_context=p_data.get('applicationContext', '')
            )
            self.principles[principle.id] = principle
            self.domains.update(principle.domains)
        
        # Load rules
        for r_data in data.get('rules', []):
            rule = JurisdictionRule(
                id=r_data['id'],
                name=r_data['name'],
                description=r_data.get('description', ''),
                domain=r_data.get('domain', ''),
                jurisdiction=r_data.get('jurisdiction', ''),
                confidence=r_data.get('confidence', 0.95),
                cross_references=r_data.get('crossReferences', []),
                metadata=r_data.get('metadata', {})
            )
            self.rules[rule.id] = rule
            if rule.domain:
                self.domains.add(rule.domain)
        
        # Load relationships
        self.relationships = data.get('relationships', [])
        
        self._loaded = True
        
        print(f"✅ Loaded:")
        print(f"   Principles: {len(self.principles)}")
        print(f"   Rules: {len(self.rules)}")
        print(f"   Domains: {len(self.domains)}")
        print(f"   Relationships: {len(self.relationships)}")
    
    def get_level1_principles(self) -> List[LegalPrinciple]:
        """Get all Level 1 first-order principles"""
        self.load()
        return list(self.principles.values())
    
    def get_principles_by_domain(self, domain: str) -> List[LegalPrinciple]:
        """Get principles applicable to a specific domain"""
        self.load()
        return [
            p for p in self.principles.values()
            if domain in p.domains
        ]
    
    def get_rules_by_domain(self, domain: str) -> List[JurisdictionRule]:
        """Get rules for a specific domain"""
        self.load()
        return [
            r for r in self.rules.values()
            if r.domain == domain
        ]
    
    def get_rules_by_jurisdiction(self, jurisdiction: str) -> List[JurisdictionRule]:
        """Get rules for a specific jurisdiction"""
        self.load()
        return [
            r for r in self.rules.values()
            if r.jurisdiction.upper() == jurisdiction.upper()
        ]
    
    def get_related_principles(self, principle_id: str) -> List[LegalPrinciple]:
        """Get principles related to a given principle"""
        self.load()
        
        if principle_id not in self.principles:
            return []
        
        principle = self.principles[principle_id]
        related = []
        
        for rel_id in principle.related_principles:
            if rel_id in self.principles:
                related.append(self.principles[rel_id])
        
        return related
    
    def get_principle_graph(self) -> Dict[str, List[str]]:
        """Get principle relationship graph"""
        self.load()
        
        graph = defaultdict(list)
        
        for rel in self.relationships:
            if rel['type'] == 'related-to':
                source = rel['source']
                target = rel['target']
                graph[source].append(target)
                if rel.get('bidirectional', False):
                    graph[target].append(source)
        
        return dict(graph)
    
    def to_legal_norms(self, include_rules: bool = True) -> List[Dict]:
        """
        Convert all principles (and optionally rules) to Norm format
        for legal attention engine integration.
        
        Args:
            include_rules: Whether to include jurisdiction rules
            
        Returns:
            List of norm dictionaries compatible with legal_attention_engine.py
        """
        self.load()
        
        norms = []
        
        # Add principles
        for principle in self.principles.values():
            norms.append(principle.to_norm())
        
        # Add rules if requested
        if include_rules:
            for rule in self.rules.values():
                norms.append(rule.to_norm())
        
        return norms
    
    def get_inference_rules_for_attention(
        self, 
        domains: Optional[List[str]] = None,
        jurisdiction: Optional[str] = None
    ) -> List[Dict]:
        """
        Get inference rules formatted for attention mechanism
        
        Args:
            domains: Filter by domains (None = all)
            jurisdiction: Filter by jurisdiction (None = all)
            
        Returns:
            List of inference rules with attention weights
        """
        self.load()
        
        rules = []
        
        # Add relevant principles
        for principle in self.principles.values():
            if domains and not any(d in principle.domains for d in domains):
                continue
            
            rule = {
                'id': principle.id,
                'type': 'principle',
                'description': principle.description,
                'attention_weight': principle.confidence,
                'domains': principle.domains,
                'inference_type': principle.inference_type,
                'metadata': {
                    'provenance': principle.provenance,
                    'application': principle.application_context
                }
            }
            rules.append(rule)
        
        # Add relevant jurisdiction rules
        for rule_obj in self.rules.values():
            if domains and rule_obj.domain not in domains:
                continue
            if jurisdiction and rule_obj.jurisdiction.upper() != jurisdiction.upper():
                continue
            
            rule = {
                'id': rule_obj.id,
                'type': 'rule',
                'description': rule_obj.description,
                'attention_weight': rule_obj.confidence,
                'domain': rule_obj.domain,
                'jurisdiction': rule_obj.jurisdiction,
                'cross_references': rule_obj.cross_references,
                'metadata': rule_obj.metadata
            }
            rules.append(rule)
        
        return rules
    
    def get_domains(self) -> List[str]:
        """Get all available legal domains"""
        self.load()
        return sorted(list(self.domains))
    
    def get_summary(self) -> Dict[str, Any]:
        """Get summary statistics"""
        self.load()
        
        return {
            'total_principles': len(self.principles),
            'total_rules': len(self.rules),
            'domains': len(self.domains),
            'relationships': len(self.relationships),
            'domains_list': self.get_domains(),
            'jurisdictions': sorted(list(set(
                r.jurisdiction for r in self.rules.values()
            ))),
            'inference_types': sorted(list(set(
                p.inference_type for p in self.principles.values()
            )))
        }


def demo():
    """Demo usage of LexLoader"""
    print("🧬 Lex Python Loader Demo")
    print("=" * 70)
    
    loader = LexLoader()
    
    # Load and show summary
    print("\n📊 Summary:")
    summary = loader.get_summary()
    for key, value in summary.items():
        if isinstance(value, list):
            print(f"   {key}: {len(value)}")
            if len(value) <= 10:
                for item in value:
                    print(f"      - {item}")
        else:
            print(f"   {key}: {value}")
    
    # Show some principles
    print("\n📚 Sample Level 1 Principles:")
    principles = loader.get_level1_principles()[:5]
    for p in principles:
        print(f"   • {p.name}")
        print(f"     {p.description}")
        print(f"     Domains: {', '.join(p.domains)}")
        print()
    
    # Show domain-specific principles
    print("⚖️  Civil Law Principles:")
    civil_principles = loader.get_principles_by_domain('civil')
    print(f"   Found {len(civil_principles)} principles")
    for p in civil_principles[:3]:
        print(f"   • {p.name}: {p.description[:60]}...")
    
    # Show jurisdiction rules
    print("\n🇿🇦 South African Rules:")
    za_rules = loader.get_rules_by_jurisdiction('ZA')
    print(f"   Found {len(za_rules)} rules")
    for r in za_rules[:3]:
        print(f"   • {r.name}")
        print(f"     Domain: {r.domain}")
        print(f"     {r.description[:60]}...")
    
    # Convert to norms
    print("\n🔄 Converting to Legal Norms:")
    norms = loader.to_legal_norms(include_rules=False)
    print(f"   Generated {len(norms)} norm objects")
    
    # Attention rules
    print("\n👁️  Attention Mechanism Rules:")
    attention_rules = loader.get_inference_rules_for_attention(
        domains=['civil', 'contract']
    )
    print(f"   Generated {len(attention_rules)} attention rules")
    
    print("\n✅ Demo complete!")


if __name__ == '__main__':
    demo()

#!/usr/bin/env python3
"""
Lex-Attention Integration Module

Integrates lex framework principles with the legal attention engine
to provide domain-specific attention weights and inference rules.

This module bridges:
- lex framework (60+ first-order principles, 300+ jurisdiction rules)
- legal_attention_engine.py (7 attention heads)
- Themis-Nemesis inference system

Usage:
    from lex_attention_integration import LexAttentionIntegration
    
    integration = LexAttentionIntegration()
    attention_weights = integration.get_attention_weights_for_case(case_data)
    inference_rules = integration.get_inference_rules(domains=['civil', 'trust'])
"""

import sys
from pathlib import Path
from typing import List, Dict, Optional, Any, Tuple
from dataclasses import dataclass
from collections import defaultdict

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

# Import lex loader
try:
    from lex_python_loader import LexLoader, LegalPrinciple, JurisdictionRule
except ImportError:
    # Try with lex prefix
    try:
        from lex.lex_python_loader import LexLoader, LegalPrinciple, JurisdictionRule
    except ImportError:
        print("⚠️  Warning: Could not import lex_python_loader")
        print("   Make sure you're running from the lex directory or adjust sys.path")
        sys.exit(1)

# Try to import legal attention engine components
try:
    sys.path.append(str(Path(__file__).parent.parent))
    from legal_attention_engine import LegalDimension, Norm
    ATTENTION_ENGINE_AVAILABLE = True
except ImportError:
    ATTENTION_ENGINE_AVAILABLE = False
    print("ℹ️  Note: legal_attention_engine not available (requires torch)")
    print("   Integration will work with dict format\n")


@dataclass
class AttentionWeights:
    """Attention weights for each legal dimension"""
    causal: float = 1.0
    intentional: float = 1.0
    temporal: float = 1.0
    normative: float = 1.0
    epistemic: float = 1.0
    deontic: float = 1.0
    counterfactual: float = 1.0
    
    def to_dict(self) -> Dict[str, float]:
        return {
            'causal': self.causal,
            'intentional': self.intentional,
            'temporal': self.temporal,
            'normative': self.normative,
            'epistemic': self.epistemic,
            'deontic': self.deontic,
            'counterfactual': self.counterfactual
        }
    
    def normalize(self) -> 'AttentionWeights':
        """Normalize weights to sum to 1.0"""
        total = sum(self.to_dict().values())
        if total == 0:
            return self
        
        return AttentionWeights(
            causal=self.causal / total,
            intentional=self.intentional / total,
            temporal=self.temporal / total,
            normative=self.normative / total,
            epistemic=self.epistemic / total,
            deontic=self.deontic / total,
            counterfactual=self.counterfactual / total
        )


class LexAttentionIntegration:
    """Integration between lex framework and legal attention engine"""
    
    # Mapping of legal domains to attention dimensions
    DOMAIN_ATTENTION_MAPPING = {
        'contract': {
            'normative': 1.5,      # Contract obligations
            'intentional': 1.3,    # Meeting of minds
            'temporal': 1.2,       # Performance timing
            'causal': 1.1,         # Breach consequences
        },
        'civil': {
            'normative': 1.3,
            'causal': 1.4,
            'intentional': 1.2,
        },
        'criminal': {
            'intentional': 1.5,    # Mens rea
            'causal': 1.4,         # Actus reus
            'normative': 1.3,      # Criminal prohibitions
            'temporal': 1.2,       # Event sequence
        },
        'trust': {
            'deontic': 1.5,        # Fiduciary duties
            'normative': 1.4,      # Trust obligations
            'intentional': 1.3,    # Trustee knowledge
            'causal': 1.2,         # Breach consequences
        },
        'property': {
            'normative': 1.4,      # Property rights
            'causal': 1.3,         # Transfer effects
            'temporal': 1.2,       # Possession timing
        },
        'procedure': {
            'temporal': 1.5,       # Procedural sequence
            'normative': 1.4,      # Procedural rules
            'epistemic': 1.3,      # Knowledge requirements
        },
        'evidence': {
            'epistemic': 1.5,      # What was known
            'temporal': 1.4,       # When it was known
            'causal': 1.3,         # Causal relevance
        },
        'administrative': {
            'normative': 1.5,      # Administrative rules
            'deontic': 1.4,        # Official duties
            'temporal': 1.3,       # Procedural timing
        }
    }
    
    # Mapping of inference types to attention dimensions
    INFERENCE_ATTENTION_MAPPING = {
        'deductive': {
            'normative': 1.4,      # Rule application
            'causal': 1.2,
        },
        'inductive': {
            'causal': 1.4,         # Pattern recognition
            'temporal': 1.3,
        },
        'abductive': {
            'counterfactual': 1.5, # Best explanation
            'causal': 1.4,
            'intentional': 1.3,
        },
        'analogical': {
            'normative': 1.3,
            'causal': 1.2,
        }
    }
    
    def __init__(self, lex_path: Optional[Path] = None):
        """Initialize integration"""
        self.loader = LexLoader(lex_path)
        self.loader.load()
        
        # Cache for attention weights
        self._domain_weights_cache: Dict[str, AttentionWeights] = {}
    
    def get_attention_weights_for_domains(
        self, 
        domains: List[str],
        normalize: bool = True
    ) -> AttentionWeights:
        """
        Get combined attention weights for multiple domains
        
        Args:
            domains: List of legal domains
            normalize: Whether to normalize weights
            
        Returns:
            Combined attention weights
        """
        weights = AttentionWeights()
        
        for domain in domains:
            domain_lower = domain.lower()
            
            if domain_lower in self.DOMAIN_ATTENTION_MAPPING:
                mapping = self.DOMAIN_ATTENTION_MAPPING[domain_lower]
                
                for dim, weight in mapping.items():
                    current = getattr(weights, dim, 1.0)
                    setattr(weights, dim, current * weight)
        
        if normalize:
            weights = weights.normalize()
        
        return weights
    
    def get_attention_weights_for_principles(
        self,
        principle_ids: List[str],
        normalize: bool = True
    ) -> AttentionWeights:
        """
        Get attention weights based on specific principles
        
        Args:
            principle_ids: List of principle IDs
            normalize: Whether to normalize weights
            
        Returns:
            Combined attention weights
        """
        weights = AttentionWeights()
        
        for principle_id in principle_ids:
            if principle_id not in self.loader.principles:
                continue
            
            principle = self.loader.principles[principle_id]
            
            # Get weights from principle domains
            domain_weights = self.get_attention_weights_for_domains(
                principle.domains,
                normalize=False
            )
            
            # Get weights from inference type
            if principle.inference_type in self.INFERENCE_ATTENTION_MAPPING:
                mapping = self.INFERENCE_ATTENTION_MAPPING[principle.inference_type]
                
                for dim, weight in mapping.items():
                    current = getattr(domain_weights, dim, 1.0)
                    setattr(domain_weights, dim, current * weight)
            
            # Combine with overall weights
            for dim in ['causal', 'intentional', 'temporal', 'normative', 
                       'epistemic', 'deontic', 'counterfactual']:
                current = getattr(weights, dim)
                domain_value = getattr(domain_weights, dim)
                setattr(weights, dim, current + domain_value - 1.0)
        
        if normalize:
            weights = weights.normalize()
        
        return weights
    
    def get_inference_rules_with_attention(
        self,
        domains: Optional[List[str]] = None,
        jurisdiction: Optional[str] = None,
        min_confidence: float = 0.0
    ) -> List[Dict[str, Any]]:
        """
        Get inference rules with attention weights
        
        Args:
            domains: Filter by domains
            jurisdiction: Filter by jurisdiction
            min_confidence: Minimum confidence threshold
            
        Returns:
            List of rules with attention weights
        """
        rules = self.loader.get_inference_rules_for_attention(
            domains=domains,
            jurisdiction=jurisdiction
        )
        
        # Add attention weights to each rule
        enriched_rules = []
        for rule in rules:
            if rule['attention_weight'] < min_confidence:
                continue
            
            # Calculate attention weights based on rule properties
            if rule['type'] == 'principle':
                principle_id = rule['id']
                attention = self.get_attention_weights_for_principles(
                    [principle_id],
                    normalize=True
                )
            else:
                # Rule: use domain
                rule_domains = [rule.get('domain', '')]
                attention = self.get_attention_weights_for_domains(
                    rule_domains,
                    normalize=True
                )
            
            rule['attention_dimensions'] = attention.to_dict()
            enriched_rules.append(rule)
        
        return enriched_rules
    
    def get_norms_for_attention_engine(
        self,
        domains: Optional[List[str]] = None,
        include_rules: bool = True
    ) -> List[Dict]:
        """
        Get norms formatted for legal attention engine
        
        Args:
            domains: Filter by domains
            include_rules: Include jurisdiction rules
            
        Returns:
            List of norm dicts with attention metadata
        """
        norms = self.loader.to_legal_norms(include_rules=include_rules)
        
        # Filter by domains if specified
        if domains:
            domains_lower = [d.lower() for d in domains]
            filtered_norms = []
            
            for norm in norms:
                norm_domains = norm['conditions'].get('domains', [])
                norm_domain = norm['conditions'].get('domain', '')
                
                if any(d in domains_lower for d in norm_domains):
                    filtered_norms.append(norm)
                elif norm_domain.lower() in domains_lower:
                    filtered_norms.append(norm)
            
            norms = filtered_norms
        
        # Add attention weights
        for norm in norms:
            if norm['norm_type'] == 'principle':
                attention = self.get_attention_weights_for_principles(
                    [norm['id']],
                    normalize=True
                )
            else:
                domains_list = norm['conditions'].get('domains', [])
                if not domains_list:
                    domains_list = [norm['conditions'].get('domain', '')]
                attention = self.get_attention_weights_for_domains(
                    domains_list,
                    normalize=True
                )
            
            norm['attention_weights'] = attention.to_dict()
        
        return norms
    
    def suggest_attention_focus(
        self,
        case_domains: List[str],
        top_n: int = 3
    ) -> List[Tuple[str, float]]:
        """
        Suggest which attention dimensions to focus on for a case
        
        Args:
            case_domains: Domains relevant to the case
            top_n: Number of top dimensions to return
            
        Returns:
            List of (dimension, weight) tuples sorted by weight
        """
        weights = self.get_attention_weights_for_domains(
            case_domains,
            normalize=True
        )
        
        weights_dict = weights.to_dict()
        sorted_weights = sorted(
            weights_dict.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return sorted_weights[:top_n]
    
    def get_summary(self) -> Dict[str, Any]:
        """Get integration summary"""
        return {
            'lex_framework': self.loader.get_summary(),
            'attention_mappings': {
                'domains': len(self.DOMAIN_ATTENTION_MAPPING),
                'inference_types': len(self.INFERENCE_ATTENTION_MAPPING)
            },
            'attention_dimensions': 7
        }


def demo():
    """Demo of lex-attention integration"""
    print("🔗 Lex-Attention Integration Demo")
    print("=" * 70)
    
    integration = LexAttentionIntegration()
    
    # Show summary
    print("\n📊 Integration Summary:")
    summary = integration.get_summary()
    print(f"   Lex Framework:")
    print(f"      Principles: {summary['lex_framework']['total_principles']}")
    print(f"      Rules: {summary['lex_framework']['total_rules']}")
    print(f"      Domains: {summary['lex_framework']['domains']}")
    print(f"   Attention Mappings:")
    print(f"      Domain mappings: {summary['attention_mappings']['domains']}")
    print(f"      Inference mappings: {summary['attention_mappings']['inference_types']}")
    print(f"   Attention Dimensions: {summary['attention_dimensions']}")
    
    # Test domain weights
    print("\n⚖️  Attention Weights for Trust Law:")
    trust_weights = integration.get_attention_weights_for_domains(['trust'])
    for dim, weight in trust_weights.to_dict().items():
        print(f"   {dim:15s}: {weight:.3f}")
    
    # Test principle weights
    print("\n📚 Attention Weights for pacta-sunt-servanda:")
    principle_weights = integration.get_attention_weights_for_principles(
        ['pacta-sunt-servanda']
    )
    for dim, weight in principle_weights.to_dict().items():
        print(f"   {dim:15s}: {weight:.3f}")
    
    # Test combined case analysis
    print("\n🔍 Attention Focus for Trust + Civil Case:")
    focus = integration.suggest_attention_focus(['trust', 'civil'], top_n=5)
    for dim, weight in focus:
        print(f"   {dim:15s}: {weight:.3f}")
    
    # Get enriched rules
    print("\n📜 Inference Rules with Attention Weights:")
    rules = integration.get_inference_rules_with_attention(
        domains=['trust'],
        min_confidence=0.9
    )
    print(f"   Found {len(rules)} high-confidence trust law rules")
    if rules:
        rule = rules[0]
        print(f"\n   Example: {rule['id']}")
        print(f"   Type: {rule['type']}")
        print(f"   Confidence: {rule['attention_weight']:.2f}")
        print(f"   Attention Dimensions:")
        for dim, weight in rule['attention_dimensions'].items():
            print(f"      {dim:15s}: {weight:.3f}")
    
    # Get norms
    print("\n🔄 Norms for Attention Engine:")
    norms = integration.get_norms_for_attention_engine(
        domains=['trust', 'civil'],
        include_rules=True
    )
    print(f"   Generated {len(norms)} norms with attention weights")
    
    print("\n✅ Demo complete!")


if __name__ == '__main__':
    demo()

"""
Legislative Corpus Analyzer

Processes legislative corpus (Companies Act, POPIA, Tax Acts, etc.)
and integrates with the neuro-symbolic engine for legal reasoning.
"""

import numpy as np
from typing import Dict, List, Any, Optional, Set
from dataclasses import dataclass, field
from enum import Enum
import json
import re


class LegislativeAct(Enum):
    """South African legislative acts relevant to the case"""
    COMPANIES_ACT = "companies_act_71_2008"
    POPIA = "popia_4_2013"
    INCOME_TAX_ACT = "income_tax_act_58_1962"
    VAT_ACT = "vat_act_89_1991"
    PREVENTION_ORGANISED_CRIME = "poca_121_1998"
    TRUST_PROPERTY_CONTROL = "trust_property_control_57_1988"
    CRIMINAL_PROCEDURE = "criminal_procedure_51_1977"


@dataclass
class LegalSection:
    """Section of a legislative act"""
    act: LegislativeAct
    section_number: str
    title: str
    content: str
    subsections: List[str] = field(default_factory=list)
    penalties: Optional[str] = None
    related_sections: List[str] = field(default_factory=list)
    embedding: np.ndarray = field(default_factory=lambda: np.zeros(64))


@dataclass
class LegalViolation:
    """Documented legal violation"""
    violation_id: str
    act: LegislativeAct
    section: str
    description: str
    entities_involved: List[str]
    evidence: List[str]
    severity: str  # 'criminal', 'civil', 'administrative'
    financial_impact: float = 0.0
    confidence: float = 0.5


class LegislativeCorpus:
    """
    Legislative Corpus Manager
    
    Manages legal sections, violations, and their relationships
    for integration with the neuro-symbolic engine.
    """
    
    def __init__(self, embedding_dim: int = 64):
        self.embedding_dim = embedding_dim
        self.sections: Dict[str, LegalSection] = {}
        self.violations: Dict[str, LegalViolation] = {}
        
        # Initialize with key sections from relevant acts
        self._init_companies_act()
        self._init_popia()
        self._init_tax_acts()
        self._init_trust_act()
    
    def _init_companies_act(self):
        """Initialize Companies Act sections"""
        sections = [
            {
                'section': '76',
                'title': 'Standards of Directors\' Conduct',
                'content': 'Directors must act in good faith, for proper purpose, and with care, skill and diligence',
                'subsections': ['76(3)(a)', '76(3)(b)', '76(3)(c)'],
                'penalties': 'Personal liability, delinquency'
            },
            {
                'section': '77',
                'title': 'Liability of Directors and Prescribed Officers',
                'content': 'Directors liable for breach of fiduciary duties, gross negligence, willful misconduct',
                'subsections': ['77(2)', '77(3)'],
                'penalties': 'Personal liability for company losses'
            },
            {
                'section': '162',
                'title': 'Declaration of Delinquency',
                'content': 'Court may declare director delinquent for gross abuse, taking personal advantage, acting with gross negligence',
                'subsections': ['162(5)(c)(iv)(aa)', '162(5)(c)(iv)(bb)', '162(5)(c)(iv)(cc)'],
                'penalties': 'Prohibition from directorship for 7 years'
            },
            {
                'section': '214',
                'title': 'Reckless Trading',
                'content': 'Carrying on business recklessly, with gross negligence, or with intent to defraud',
                'subsections': ['214(1)', '214(2)'],
                'penalties': 'Personal liability, criminal prosecution'
            }
        ]
        
        for s in sections:
            self.add_section(
                LegislativeAct.COMPANIES_ACT,
                s['section'],
                s['title'],
                s['content'],
                s.get('subsections', []),
                s.get('penalties')
            )
    
    def _init_popia(self):
        """Initialize POPIA sections"""
        sections = [
            {
                'section': '19',
                'title': 'Security Safeguards',
                'content': 'Responsible party must secure personal information against unauthorized access',
                'penalties': 'Administrative fine up to R10 million'
            },
            {
                'section': '20',
                'title': 'Information Officer Obligations',
                'content': 'Information officer must ensure compliance with POPIA conditions',
                'penalties': 'Administrative fine, criminal prosecution'
            },
            {
                'section': '21',
                'title': 'Processing Limitation',
                'content': 'Personal information may only be processed with consent or lawful basis',
                'penalties': 'Administrative fine up to R10 million'
            },
            {
                'section': '105',
                'title': 'Offences',
                'content': 'Criminal offence to knowingly or recklessly obtain or disclose personal information unlawfully',
                'penalties': 'Fine or imprisonment up to 10 years'
            }
        ]
        
        for s in sections:
            self.add_section(
                LegislativeAct.POPIA,
                s['section'],
                s['title'],
                s['content'],
                s.get('subsections', []),
                s.get('penalties')
            )
    
    def _init_tax_acts(self):
        """Initialize Tax Act sections"""
        sections = [
            {
                'act': LegislativeAct.INCOME_TAX_ACT,
                'section': '235',
                'title': 'Tax Evasion',
                'content': 'Wilful evasion of tax or assistance in tax evasion',
                'penalties': 'Fine up to R2 million and/or imprisonment up to 5 years'
            },
            {
                'act': LegislativeAct.INCOME_TAX_ACT,
                'section': '234',
                'title': 'Failure to Submit Returns',
                'content': 'Failure to submit accurate tax returns',
                'penalties': 'Administrative penalties, criminal prosecution'
            },
            {
                'act': LegislativeAct.INCOME_TAX_ACT,
                'section': '75',
                'title': 'False Statements',
                'content': 'Making false statements to SARS',
                'penalties': 'Criminal prosecution'
            },
            {
                'act': LegislativeAct.VAT_ACT,
                'section': '59',
                'title': 'False VAT Returns',
                'content': 'Submitting false VAT returns',
                'penalties': 'Criminal prosecution, penalties'
            },
            {
                'act': LegislativeAct.VAT_ACT,
                'section': '60',
                'title': 'Fraudulent Input Tax Claims',
                'content': 'Claiming fraudulent input tax deductions',
                'penalties': 'Criminal prosecution, repayment with interest'
            }
        ]
        
        for s in sections:
            self.add_section(
                s['act'],
                s['section'],
                s['title'],
                s['content'],
                s.get('subsections', []),
                s.get('penalties')
            )
    
    def _init_trust_act(self):
        """Initialize Trust Property Control Act sections"""
        sections = [
            {
                'section': '9',
                'title': 'Fiduciary Duties of Trustees',
                'content': 'Trustees must act with care, diligence and skill in administering trust property',
                'penalties': 'Personal liability, removal as trustee'
            },
            {
                'section': '11',
                'title': 'Duty to Keep Records',
                'content': 'Trustees must keep proper records of trust administration',
                'penalties': 'Administrative penalties'
            }
        ]
        
        for s in sections:
            self.add_section(
                LegislativeAct.TRUST_PROPERTY_CONTROL,
                s['section'],
                s['title'],
                s['content'],
                s.get('subsections', []),
                s.get('penalties')
            )
    
    def add_section(self, act: LegislativeAct, section_number: str,
                   title: str, content: str, 
                   subsections: Optional[List[str]] = None,
                   penalties: Optional[str] = None) -> LegalSection:
        """Add a legal section"""
        section_id = f"{act.value}_{section_number}"
        
        section = LegalSection(
            act=act,
            section_number=section_number,
            title=title,
            content=content,
            subsections=subsections or [],
            penalties=penalties,
            embedding=self._create_section_embedding(title, content)
        )
        
        self.sections[section_id] = section
        return section
    
    def _create_section_embedding(self, title: str, content: str) -> np.ndarray:
        """Create embedding for legal section"""
        embedding = np.zeros(self.embedding_dim)
        
        # Simple hash-based embedding
        text = f"{title} {content}".lower()
        words = text.split()
        
        for i, word in enumerate(words[:self.embedding_dim]):
            word_hash = hash(word) % self.embedding_dim
            embedding[word_hash] += 1.0 / (i + 1)
        
        # Normalize
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = embedding / norm
        
        return embedding
    
    def add_violation(self, violation_id: str, act: LegislativeAct,
                     section: str, description: str,
                     entities_involved: List[str],
                     evidence: List[str],
                     severity: str = 'civil',
                     financial_impact: float = 0.0) -> LegalViolation:
        """Add a documented violation"""
        # Calculate confidence based on evidence
        confidence = min(1.0, len(evidence) * 0.15 + 0.2)
        
        violation = LegalViolation(
            violation_id=violation_id,
            act=act,
            section=section,
            description=description,
            entities_involved=entities_involved,
            evidence=evidence,
            severity=severity,
            financial_impact=financial_impact,
            confidence=confidence
        )
        
        self.violations[violation_id] = violation
        return violation
    
    def find_applicable_sections(self, violation_type: str) -> List[LegalSection]:
        """Find applicable legal sections for a violation type"""
        applicable = []
        
        keywords = violation_type.lower().split()
        
        for section in self.sections.values():
            section_text = f"{section.title} {section.content}".lower()
            
            # Check for keyword matches
            matches = sum(1 for kw in keywords if kw in section_text)
            if matches > 0:
                applicable.append(section)
        
        return applicable
    
    def evaluate_violation_severity(self, violation: LegalViolation) -> Dict[str, Any]:
        """Evaluate the severity of a violation"""
        section_id = f"{violation.act.value}_{violation.section}"
        section = self.sections.get(section_id)
        
        result = {
            'violation_id': violation.violation_id,
            'act': violation.act.value,
            'section': violation.section,
            'severity': violation.severity,
            'confidence': violation.confidence,
            'financial_impact': violation.financial_impact
        }
        
        if section:
            result['section_title'] = section.title
            result['penalties'] = section.penalties
            
            # Determine threshold
            if violation.severity == 'criminal' and violation.confidence >= 0.95:
                result['threshold'] = 'criminal_95%'
                result['prosecution_recommended'] = True
            elif violation.confidence >= 0.5:
                result['threshold'] = 'civil_50%'
                result['prosecution_recommended'] = violation.severity == 'criminal'
            else:
                result['threshold'] = 'insufficient'
                result['prosecution_recommended'] = False
        
        return result
    
    def generate_violation_report(self, entity_id: str) -> Dict[str, Any]:
        """Generate violation report for an entity"""
        entity_violations = [
            v for v in self.violations.values()
            if entity_id in v.entities_involved
        ]
        
        report = {
            'entity_id': entity_id,
            'total_violations': len(entity_violations),
            'violations_by_act': {},
            'violations_by_severity': {'criminal': 0, 'civil': 0, 'administrative': 0},
            'total_financial_impact': 0.0,
            'violations': []
        }
        
        for v in entity_violations:
            # Count by act
            act_name = v.act.value
            if act_name not in report['violations_by_act']:
                report['violations_by_act'][act_name] = 0
            report['violations_by_act'][act_name] += 1
            
            # Count by severity
            report['violations_by_severity'][v.severity] += 1
            
            # Sum financial impact
            report['total_financial_impact'] += v.financial_impact
            
            # Add violation details
            report['violations'].append(self.evaluate_violation_severity(v))
        
        # Determine overall threshold
        criminal_count = report['violations_by_severity']['criminal']
        if criminal_count > 0:
            avg_confidence = np.mean([
                v['confidence'] for v in report['violations']
                if v['severity'] == 'criminal'
            ])
            if avg_confidence >= 0.95:
                report['overall_threshold'] = 'criminal_95%'
            elif avg_confidence >= 0.5:
                report['overall_threshold'] = 'civil_50%'
            else:
                report['overall_threshold'] = 'insufficient'
        elif report['total_violations'] > 0:
            report['overall_threshold'] = 'civil_50%'
        else:
            report['overall_threshold'] = 'no_violations'
        
        return report
    
    def export_corpus(self) -> Dict[str, Any]:
        """Export legislative corpus"""
        return {
            'sections': [
                {
                    'act': s.act.value,
                    'section_number': s.section_number,
                    'title': s.title,
                    'content': s.content,
                    'subsections': s.subsections,
                    'penalties': s.penalties
                }
                for s in self.sections.values()
            ],
            'violations': [
                {
                    'violation_id': v.violation_id,
                    'act': v.act.value,
                    'section': v.section,
                    'description': v.description,
                    'entities_involved': v.entities_involved,
                    'evidence': v.evidence,
                    'severity': v.severity,
                    'financial_impact': v.financial_impact,
                    'confidence': v.confidence
                }
                for v in self.violations.values()
            ],
            'statistics': {
                'section_count': len(self.sections),
                'violation_count': len(self.violations),
                'acts_covered': list(set(s.act.value for s in self.sections.values()))
            }
        }


class LegislativeAnalyzer:
    """
    Legislative Analyzer
    
    Integrates legislative corpus with entity-relation models
    for comprehensive legal analysis.
    """
    
    def __init__(self, corpus: Optional[LegislativeCorpus] = None):
        self.corpus = corpus or LegislativeCorpus()
    
    def analyze_entity_violations(self, entity: Dict[str, Any],
                                 events: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze violations for an entity based on events"""
        entity_id = entity.get('entity_id', entity.get('id', 'unknown'))
        
        violations_found = []
        
        for event in events:
            # Check if entity is involved
            entities_involved = event.get('entities_involved', [])
            perpetrators = event.get('perpetrators', [])
            
            if entity_id in entities_involved or entity_id in perpetrators:
                # Determine violation type from event
                event_type = event.get('event_type', '').lower()
                category = event.get('category', '').lower()
                
                # Map event to potential violations
                if 'fraud' in event_type or 'fraud' in category:
                    violations_found.append({
                        'act': LegislativeAct.COMPANIES_ACT,
                        'section': '214',
                        'severity': 'criminal',
                        'event': event
                    })
                
                if 'director' in event_type or 'misconduct' in category:
                    violations_found.append({
                        'act': LegislativeAct.COMPANIES_ACT,
                        'section': '76',
                        'severity': 'civil',
                        'event': event
                    })
                
                if 'data' in event_type or 'personal' in category or 'popi' in category:
                    violations_found.append({
                        'act': LegislativeAct.POPIA,
                        'section': '105',
                        'severity': 'criminal',
                        'event': event
                    })
                
                if 'tax' in event_type or 'sars' in category:
                    violations_found.append({
                        'act': LegislativeAct.INCOME_TAX_ACT,
                        'section': '235',
                        'severity': 'criminal',
                        'event': event
                    })
                
                if 'trust' in event_type or 'fiduciary' in category:
                    violations_found.append({
                        'act': LegislativeAct.TRUST_PROPERTY_CONTROL,
                        'section': '9',
                        'severity': 'civil',
                        'event': event
                    })
        
        # Register violations
        for i, v in enumerate(violations_found):
            violation_id = f"{entity_id}_violation_{i+1}"
            event = v['event']
            
            self.corpus.add_violation(
                violation_id=violation_id,
                act=v['act'],
                section=v['section'],
                description=event.get('description', ''),
                entities_involved=[entity_id],
                evidence=event.get('evidence', []),
                severity=v['severity'],
                financial_impact=event.get('financial_impact', 0)
            )
        
        # Generate report
        return self.corpus.generate_violation_report(entity_id)
    
    def cross_reference_evidence(self, evidence_files: List[str],
                                violations: List[LegalViolation]) -> Dict[str, Any]:
        """Cross-reference evidence files with violations"""
        cross_ref = {
            'evidence_to_violations': {},
            'violations_to_evidence': {},
            'coverage': {}
        }
        
        for evidence in evidence_files:
            cross_ref['evidence_to_violations'][evidence] = []
            
            for violation in violations:
                if evidence in violation.evidence:
                    cross_ref['evidence_to_violations'][evidence].append(
                        violation.violation_id
                    )
        
        for violation in violations:
            cross_ref['violations_to_evidence'][violation.violation_id] = violation.evidence
            
            # Calculate coverage
            if violation.evidence:
                cross_ref['coverage'][violation.violation_id] = len(violation.evidence)
            else:
                cross_ref['coverage'][violation.violation_id] = 0
        
        return cross_ref

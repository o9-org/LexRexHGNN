#!/usr/bin/env node

/**
 * Lex Scheme Parser
 * 
 * Parses Scheme (.scm) files from the lex framework and converts them to JSON
 * for integration with the database inference system.
 * 
 * Handles:
 * - Level 1 first-order principles (lv1/known_laws.scm)
 * - Jurisdiction-specific frameworks (civ/za/, cri/za/, etc.)
 * - Principle relationships and derivations
 * - Domain classifications
 */

const fs = require('fs');
const path = require('path');

class LexSchemeParser {
  constructor(lexRootPath = path.join(__dirname)) {
    this.lexRootPath = lexRootPath;
    this.principles = new Map();
    this.rules = new Map();
    this.domains = new Set();
    this.relationships = [];
  }

  /**
   * Parse all Scheme files in the lex framework
   */
  parseAll() {
    console.log('🔍 Parsing lex framework Scheme files...\n');
    
    // Parse Level 1 first-order principles
    this.parseKnownLaws();
    
    // Parse jurisdiction-specific frameworks
    this.parseJurisdictionFrameworks();
    
    return {
      principles: Array.from(this.principles.values()),
      rules: Array.from(this.rules.values()),
      domains: Array.from(this.domains),
      relationships: this.relationships,
      summary: {
        principleCount: this.principles.size,
        ruleCount: this.rules.size,
        domainCount: this.domains.size,
        relationshipCount: this.relationships.length
      }
    };
  }

  /**
   * Parse known_laws.scm - Level 1 first-order principles
   */
  parseKnownLaws() {
    const knownLawsPath = path.join(this.lexRootPath, 'lv1', 'known_laws.scm');
    
    if (!fs.existsSync(knownLawsPath)) {
      console.warn(`⚠️  Warning: ${knownLawsPath} not found`);
      return;
    }

    console.log('📚 Parsing Level 1: known_laws.scm');
    const content = fs.readFileSync(knownLawsPath, 'utf-8');
    
    // Pattern to match principle definitions
    // (define principle-name
    //   (make-principle
    //    'name 'principle-name
    //    'description "..."
    //    ...))
    const definePattern = /\(define\s+([\w-]+)\s+\(make-principle\s+([\s\S]*?)\)\)/g;
    
    let match;
    let count = 0;
    
    while ((match = definePattern.exec(content)) !== null) {
      const varName = match[1];
      const body = match[2];
      
      const principle = this.parsePrincipleBody(varName, body);
      if (principle) {
        this.principles.set(principle.id, principle);
        
        // Add domains
        if (principle.domains) {
          principle.domains.forEach(d => this.domains.add(d));
        }
        
        // Add relationships
        if (principle.relatedPrinciples) {
          principle.relatedPrinciples.forEach(related => {
            this.relationships.push({
              type: 'related-to',
              source: principle.id,
              target: related,
              strength: 0.9,
              bidirectional: true
            });
          });
        }
        
        count++;
      }
    }
    
    console.log(`  ✅ Extracted ${count} Level 1 principles\n`);
  }

  /**
   * Parse the body of a make-principle call
   */
  parsePrincipleBody(varName, body) {
    const principle = {
      id: varName,
      name: varName,
      level: 1,
      confidence: 1.0,
      type: 'principle'
    };

    // Extract attributes using regex
    const patterns = {
      name: /'name\s+'([\w-]+)/,
      description: /'description\s+"([^"]+)"/,
      domain: /'domain\s+'?\(([^)]+)\)/,
      provenance: /'provenance\s+"([^"]+)"/,
      relatedPrinciples: /'related-principles\s+'?\(([^)]+)\)/,
      inferenceType: /'inference-type\s+'([\w-]+)/,
      applicationContext: /'application-context\s+"([^"]+)"/,
      confidence: /'confidence\s+([\d.]+)/
    };

    for (const [key, pattern] of Object.entries(patterns)) {
      const match = body.match(pattern);
      if (match) {
        let value = match[1].trim();
        
        switch (key) {
          case 'domain':
            // Parse list of domains
            principle.domains = value.split(/\s+/).filter(d => d.length > 0);
            break;
          case 'relatedPrinciples':
            // Parse list of related principles
            principle.relatedPrinciples = value.split(/\s+/).filter(r => r.length > 0);
            break;
          case 'inferenceType':
            principle.inferenceType = value;
            break;
          case 'applicationContext':
            principle.applicationContext = value;
            break;
          case 'description':
            principle.description = value;
            break;
          case 'provenance':
            principle.provenance = value;
            break;
          case 'confidence':
            principle.confidence = parseFloat(value);
            break;
        }
      }
    }

    return principle;
  }

  /**
   * Parse jurisdiction-specific frameworks
   */
  parseJurisdictionFrameworks() {
    const jurisdictionDirs = [
      'civ', 'cri', 'trs', 'adm', 'lab', 'env', 'int', 
      'cst', 'civ-proc', 'cmp', 'eth', 'evid', 'frn', 'prof-eth'
    ];

    for (const dir of jurisdictionDirs) {
      const dirPath = path.join(this.lexRootPath, dir);
      if (fs.existsSync(dirPath)) {
        this.parseJurisdictionDir(dir, dirPath);
      }
    }
  }

  /**
   * Parse a jurisdiction directory
   */
  parseJurisdictionDir(domainCode, dirPath) {
    // Look for .scm files in za/ subdirectory
    const zaDir = path.join(dirPath, 'za');
    if (!fs.existsSync(zaDir)) {
      return;
    }

    const files = fs.readdirSync(zaDir);
    const scmFiles = files.filter(f => f.endsWith('.scm') && !f.includes('enhanced'));

    for (const file of scmFiles) {
      const filePath = path.join(zaDir, file);
      this.parseJurisdictionFile(domainCode, 'ZA', filePath);
    }
  }

  /**
   * Parse a jurisdiction-specific Scheme file
   */
  parseJurisdictionFile(domainCode, jurisdiction, filePath) {
    console.log(`📄 Parsing ${domainCode}/${jurisdiction}: ${path.basename(filePath)}`);
    
    const content = fs.readFileSync(filePath, 'utf-8');
    
    // Extract framework metadata
    const metadataMatch = content.match(/\(define framework-metadata\s+\(list([\s\S]*?)\)\)/);
    let metadata = {
      domain: domainCode,
      jurisdiction: jurisdiction
    };
    
    if (metadataMatch) {
      const metadataBody = metadataMatch[1];
      
      // Extract metadata fields
      const nameMatch = metadataBody.match(/\(cons 'name "([^"]+)"\)/);
      const versionMatch = metadataBody.match(/\(cons 'version "([^"]+)"\)/);
      const confidenceMatch = metadataBody.match(/\(cons 'confidence-base ([\d.]+)\)/);
      
      if (nameMatch) metadata.name = nameMatch[1];
      if (versionMatch) metadata.version = versionMatch[1];
      if (confidenceMatch) metadata.confidenceBase = parseFloat(confidenceMatch[1]);
    }

    // Extract function definitions (rules)
    // Pattern: (define (function-name params...) "docstring" ...)
    const functionPattern = /\(define\s+\(([\w-?]+)[^)]*\)\s+"([^"]+)"[\s\S]*?\)\s*(?=\n\(define|\n\n|$)/g;
    
    let match;
    let count = 0;
    
    while ((match = functionPattern.exec(content)) !== null) {
      const functionName = match[1];
      const docstring = match[2];
      
      // Extract cross-references to Level 1 principles
      const crossRefMatch = docstring.match(/Cross-reference:\s+([\w-,\s]+)\s+\(Level\s+1\)/i);
      let crossRefs = [];
      if (crossRefMatch) {
        crossRefs = crossRefMatch[1].split(',').map(s => s.trim());
      }

      const rule = {
        id: `${domainCode}-${jurisdiction}-${functionName}`,
        name: functionName,
        domain: domainCode,
        jurisdiction: jurisdiction,
        description: docstring,
        level: 2,
        type: 'rule',
        confidence: metadata.confidenceBase || 0.95,
        crossReferences: crossRefs,
        metadata: metadata
      };

      this.rules.set(rule.id, rule);
      
      // Create derivation relationships to Level 1 principles
      crossRefs.forEach(principleRef => {
        this.relationships.push({
          type: 'derives-from',
          source: rule.id,
          target: principleRef,
          strength: 0.95,
          bidirectional: false
        });
      });
      
      count++;
    }
    
    if (count > 0) {
      console.log(`  ✅ Extracted ${count} rules\n`);
    }
  }

  /**
   * Convert to database-ready format
   */
  toDatabaseFormat() {
    const result = this.parseAll();
    
    return {
      // Inference rules table format
      inferenceRules: result.principles.map(p => ({
        rule_name: p.name,
        rule_type: 'themis',
        description: p.description || `Level 1 principle: ${p.name}`,
        conditions: JSON.stringify({
          type: 'principle',
          level: p.level,
          domains: p.domains || []
        }),
        consequences: JSON.stringify({
          principle: p.name,
          inferenceType: p.inferenceType || 'deductive'
        }),
        strength: p.confidence * 100,
        priority: 1,
        metadata: JSON.stringify({
          provenance: p.provenance,
          applicationContext: p.applicationContext,
          relatedPrinciples: p.relatedPrinciples || []
        })
      })),
      
      // Additional rules from jurisdiction frameworks
      jurisdictionRules: result.rules.map(r => ({
        rule_name: r.name,
        rule_type: 'themis',
        description: r.description,
        conditions: JSON.stringify({
          type: 'rule',
          level: r.level,
          domain: r.domain,
          jurisdiction: r.jurisdiction
        }),
        consequences: JSON.stringify({
          rule: r.name,
          crossReferences: r.crossReferences
        }),
        strength: r.confidence * 100,
        priority: 2,
        metadata: JSON.stringify(r.metadata)
      })),
      
      // Summary
      summary: result.summary
    };
  }

  /**
   * Export to JSON file
   */
  exportToJSON(outputPath) {
    const data = this.parseAll();
    const dbFormat = this.toDatabaseFormat();
    
    const output = {
      timestamp: new Date().toISOString(),
      lexFrameworkVersion: '2.1',
      ...data,
      databaseFormat: dbFormat
    };

    fs.writeFileSync(outputPath, JSON.stringify(output, null, 2));
    console.log(`\n💾 Exported to ${outputPath}`);
    console.log('\n📊 Summary:');
    console.log(`   Principles: ${data.summary.principleCount}`);
    console.log(`   Rules: ${data.summary.ruleCount}`);
    console.log(`   Domains: ${data.summary.domainCount}`);
    console.log(`   Relationships: ${data.summary.relationshipCount}`);
    
    return output;
  }
}

// CLI usage
if (require.main === module) {
  const parser = new LexSchemeParser();
  const outputPath = path.join(__dirname, 'lex-framework-parsed.json');
  parser.exportToJSON(outputPath);
}

module.exports = LexSchemeParser;

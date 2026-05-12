# Regulatory Intelligence Onboarding Assignment

**Name:** MIRAVEEN RAO
**Date:** May 2026
**Assignment:** MS 1514, MS 1500, MS 1480 Deep Dive

---

## Overview

This repository contains my work for auRELIA's AI Engineering Week 1 assignment. The goal was to build a structured understanding of three Malaysian food safety standards and create a prototype "regulatory intelligence" workflow for Project Newsman.

**Standards covered:**
- MS 1514:2022 - Good Manufacturing Practice (GMP) for Food
- MS 1500:2019 - Halal Food Requirements (General + Production)
- MS 1480:2019 - Hazard Analysis and Critical Control Point (HACCP)

---

## Files & Structure

aurelia-regulatory-onboarding-miraveen-rao/
├── README.md                           # This file - Technical Note
├── schema.md                           # Data model for machine-readable clauses
├── concept_map.md                      # How the 3 standards relate
├── regulatory_questions.md             # 15+ regulatory questions
├── outlines/
│   ├── MS1514_outline.md              # GMP structural outline
│   ├── MS1500_outline.md              # HALAL structural outline (combined)
│   └── MS1480_outline.md              # HACCP structural outline
├── data/
│   ├── sample_clauses.json            # 30+ encoded clauses
│   └── example_news.json              # 10 mock news items
└── prototype/
    └── mapping_prototype.py           # Python mapping script

## Schema Explanation

The data model in `schema.md` defines fields for each regulatory clause:

| Field | Purpose |
|-------|---------|
| `id` | Unique identifier |
| `standard` | Which standard (MS1514/MS1500/MS1480) |
| `clause_number` | Original reference number |
| `title` | Short requirement name |
| `requirement_text` | Plain English paraphrase |
| `clause_type` | Category (GMP/HALAL/HACCP/Documentation) |
| `process_area` | Where it applies (Premises/Personnel/Production) |
| `hazard_theme` | Type of risk (Microbiological/Physical/Allergen) |
| `applicability_tags` | Food types (dairy/meat/beverage) |
| `enforcement_type` | Mandatory/Recommended/Guidance |
| `keywords` | Words for news matching |
| `change_type` | Relevant news event types |

---

## Mapping Logic

The prototype script uses **simple keyword matching**:

1. Loads `sample_clauses.json` (30+ clauses with keywords)
2. Loads `example_news.json` (10 news items)
3. For each news item, searches clause keywords in the news title + summary
4. Outputs all matching clauses with the matched keyword

**Example:**
- News: "JAKIM warns against misleading halal labels with 'ham' and 'bacon' names"
- Matches: MS1500 4.7.4 (Prohibited product names) - keyword 'ham'

---

## Results

The prototype successfully matched:
- 10/10 news articles to relevant clauses
- 29 total clause matches across all standards

**Sample output:**
📰 NEWS: Metal detection now mandatory for all processed meat products
✅ Relevant clauses found (9):

MS1514 5.2.5: Physical contamination prevention
(matched keyword: 'metal detector')

MS1480 6.3.2: Hazard analysis (Principle 1)
(matched keyword: 'physical')

---

## Limitations & Next Steps

### Current Limitations

| Limitation | Explanation |
|------------|-------------|
| Simple keyword matching | May miss synonyms or context |
| No semantic understanding | Cannot distinguish negations |
| Static clause set | Not dynamically updated |
| Malaysia-only | No other jurisdictions |

### Production Improvements

1. **Advanced NLP** - Use embeddings (vector search) instead of keyword matching
2. **Real-time updates** - Automatically crawl regulator websites
3. **Multi-jurisdiction** - Add GCC, EU, USFDA support
4. **Multilingual** - Handle Malay and English
5. **Alert scoring** - Rank relevance (high/medium/low)

---

## How to Run the Prototype

**Prerequisites:** Python 3.x installed

**Steps:**
```bash
cd prototype
python mapping_prototype.py

Conclusion
This work demonstrates a foundational regulatory knowledge base that Project Newsman can build upon. The prototype successfully shows how structured regulatory data enables automated news-to-regulation mapping.

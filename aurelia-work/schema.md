\# Regulatory Knowledge Schema - Data Model



\## Overview



This schema defines how regulatory clauses from MS 1514, MS 1500, and MS 1480 are structured for machine-readability. The AI system (Project Newsman) will use this structure to understand and match news articles to relevant clauses.



\## Field Definitions



| Field | Type | Description | Example |

|-------|------|-------------|---------|

| `id` | string | Unique identifier for the clause | "MS1514-5.2.7" |

| `standard` | string | Standard name | "MS1514", "MS1500", "MS1480" |

| `clause\_number` | string | Original clause number from standard | "5.2.7", "4.1.2" |

| `title` | string | Short name of the requirement | "Allergen cross-contact control" |

| `requirement\_text` | string | Brief paraphrase of what is required | "Controls to prevent cross contamination from allergens" |

| `clause\_type` | string | Category of requirement | "GMP", "HALAL", "HACCP", "Documentation", "Process Control", "Certification" |

| `process\_area` | string | Where in the business this applies | "Premises", "Personnel", "Equipment", "Production", "Storage", "Transport", "Slaughtering" |

| `hazard\_theme` | string | Type of risk/hazard addressed | "Microbiological", "Physical Contamination", "Chemical", "Allergen", "Religious Compliance" |

| `applicability\_tags` | array | What food types this applies to | \["dairy", "meat", "beverage", "bakery", "ready-to-eat"] |

| `enforcement\_type` | string | Legal requirement level | "Mandatory", "Recommended", "Guidance" |

| `keywords` | array | Words/phrases for news matching | \["allergen", "cross-contact", "cleaning"] |

| `change\_type` | array | Types of news events relevant to this clause | \["new regulation", "guideline update", "enforcement", "recall"] |



\## JSON Schema Example



```json

{

&#x20; "id": "MS1514-5.2.7",

&#x20; "standard": "MS1514",

&#x20; "clause\_number": "5.2.7",

&#x20; "title": "Allergen cross-contact control",

&#x20; "requirement\_text": "Controls to prevent cross contamination from foods containing allergens to other foods",

&#x20; "clause\_type": "GMP",

&#x20; "process\_area": "Production",

&#x20; "hazard\_theme": "Allergen",

&#x20; "applicability\_tags": \["bakery", "beverage", "dairy", "ready-to-eat"],

&#x20; "enforcement\_type": "Mandatory",

&#x20; "keywords": \["allergen", "cross-contact", "cross contamination", "cleaning", "line changeover"],

&#x20; "change\_type": \["guideline update", "enforcement"]

}


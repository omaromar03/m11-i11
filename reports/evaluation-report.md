# M11 Integration Evaluation Report

## Headline

- NER F1: 1.000
- NER precision: 1.000
- NER recall: 1.000
- NL->Cypher EM: 1.000
- RAG grounding rate: 1.000

## Per-Endpoint Detail

### NER /extract

| document_id | gold | prediction | tp | fp | fn | pass |
| --- | --- | --- | --- | --- | --- | --- |
| doc-001 | [{'entity_text': 'Acme Corp', 'entity_label': 'ORG'}, {'entity_text': 'Globex', 'entity_label': 'ORG'}, {'entity_text... | [{'entity_text': 'Acme Corp', 'entity_label': 'ORG'}, {'entity_text': 'Globex', 'entity_label': 'ORG'}, {'entity_text... | 3 | 0 | 0 | True |
| doc-002 | [{'entity_text': 'Jane Smith', 'entity_label': 'PER'}, {'entity_text': 'OpenAI', 'entity_label': 'ORG'}, {'entity_tex... | [{'entity_text': 'Jane Smith', 'entity_label': 'PER'}, {'entity_text': 'OpenAI', 'entity_label': 'ORG'}, {'entity_tex... | 3 | 0 | 0 | True |
| doc-003 | [{'entity_text': 'Berlin', 'entity_label': 'LOC'}] | [{'entity_text': 'Berlin', 'entity_label': 'LOC'}] | 1 | 0 | 0 | True |
| doc-004 | [{'entity_text': 'Microsoft', 'entity_label': 'ORG'}, {'entity_text': 'Apple', 'entity_label': 'ORG'}] | [{'entity_text': 'Microsoft', 'entity_label': 'ORG'}, {'entity_text': 'Apple', 'entity_label': 'ORG'}] | 2 | 0 | 0 | True |
| doc-005 | [{'entity_text': 'Maria Garcia', 'entity_label': 'PER'}, {'entity_text': 'Paris', 'entity_label': 'LOC'}] | [{'entity_text': 'Maria Garcia', 'entity_label': 'PER'}, {'entity_text': 'Paris', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-006 | [{'entity_text': 'Google', 'entity_label': 'ORG'}, {'entity_text': 'Tokyo', 'entity_label': 'LOC'}] | [{'entity_text': 'Google', 'entity_label': 'ORG'}, {'entity_text': 'Tokyo', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-007 | [{'entity_text': 'Amazon Web Services', 'entity_label': 'ORG'}, {'entity_text': 'Seattle', 'entity_label': 'LOC'}] | [{'entity_text': 'Amazon Web Services', 'entity_label': 'ORG'}, {'entity_text': 'Seattle', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-008 | [{'entity_text': 'Elena Rossi', 'entity_label': 'PER'}, {'entity_text': 'MIT', 'entity_label': 'ORG'}] | [{'entity_text': 'Elena Rossi', 'entity_label': 'PER'}, {'entity_text': 'MIT', 'entity_label': 'ORG'}] | 2 | 0 | 0 | True |
| doc-009 | [{'entity_text': 'Tesla', 'entity_label': 'ORG'}, {'entity_text': 'Shanghai', 'entity_label': 'LOC'}] | [{'entity_text': 'Tesla', 'entity_label': 'ORG'}, {'entity_text': 'Shanghai', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-010 | [{'entity_text': 'Russia', 'entity_label': 'LOC'}, {'entity_text': 'India', 'entity_label': 'LOC'}, {'entity_text': '... | [{'entity_text': 'Russia', 'entity_label': 'LOC'}, {'entity_text': 'India', 'entity_label': 'LOC'}, {'entity_text': '... | 3 | 0 | 0 | True |
| doc-011 | [{'entity_text': 'Bank of America', 'entity_label': 'ORG'}, {'entity_text': 'New York', 'entity_label': 'LOC'}] | [{'entity_text': 'Bank of America', 'entity_label': 'ORG'}, {'entity_text': 'New York', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-012 | [{'entity_text': 'Nvidia', 'entity_label': 'ORG'}, {'entity_text': 'Intel', 'entity_label': 'ORG'}] | [{'entity_text': 'Nvidia', 'entity_label': 'ORG'}, {'entity_text': 'Intel', 'entity_label': 'ORG'}] | 2 | 0 | 0 | True |
| doc-013 | [{'entity_text': 'Pedro Alvarez', 'entity_label': 'PER'}, {'entity_text': 'IBM', 'entity_label': 'ORG'}, {'entity_tex... | [{'entity_text': 'Pedro Alvarez', 'entity_label': 'PER'}, {'entity_text': 'IBM', 'entity_label': 'ORG'}, {'entity_tex... | 3 | 0 | 0 | True |
| doc-014 | [{'entity_text': 'World Bank', 'entity_label': 'ORG'}, {'entity_text': 'Africa', 'entity_label': 'LOC'}] | [{'entity_text': 'World Bank', 'entity_label': 'ORG'}, {'entity_text': 'Africa', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-015 | [{'entity_text': 'Sarah Johnson', 'entity_label': 'PER'}, {'entity_text': 'London', 'entity_label': 'LOC'}, {'entity_... | [{'entity_text': 'Sarah Johnson', 'entity_label': 'PER'}, {'entity_text': 'London', 'entity_label': 'LOC'}, {'entity_... | 3 | 0 | 0 | True |
| doc-016 | [{'entity_text': 'Reuters', 'entity_label': 'ORG'}, {'entity_text': 'BP', 'entity_label': 'ORG'}, {'entity_text': 'Sh... | [{'entity_text': 'Reuters', 'entity_label': 'ORG'}, {'entity_text': 'BP', 'entity_label': 'ORG'}, {'entity_text': 'Sh... | 3 | 0 | 0 | True |
| doc-017 | [{'entity_text': 'Carlos Mendes', 'entity_label': 'PER'}, {'entity_text': 'Petrobras', 'entity_label': 'ORG'}] | [{'entity_text': 'Carlos Mendes', 'entity_label': 'PER'}, {'entity_text': 'Petrobras', 'entity_label': 'ORG'}] | 2 | 0 | 0 | True |
| doc-018 | [{'entity_text': 'Toyota', 'entity_label': 'ORG'}, {'entity_text': 'Aichi', 'entity_label': 'LOC'}] | [{'entity_text': 'Toyota', 'entity_label': 'ORG'}, {'entity_text': 'Aichi', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-019 | [{'entity_text': 'Federal Reserve', 'entity_label': 'ORG'}, {'entity_text': 'Washington', 'entity_label': 'LOC'}] | [{'entity_text': 'Federal Reserve', 'entity_label': 'ORG'}, {'entity_text': 'Washington', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-020 | [{'entity_text': 'Linda Park', 'entity_label': 'PER'}, {'entity_text': 'Samsung', 'entity_label': 'ORG'}, {'entity_te... | [{'entity_text': 'Linda Park', 'entity_label': 'PER'}, {'entity_text': 'Samsung', 'entity_label': 'ORG'}, {'entity_te... | 3 | 0 | 0 | True |
| doc-021 | [{'entity_text': 'Volkswagen', 'entity_label': 'ORG'}, {'entity_text': 'Germany', 'entity_label': 'LOC'}, {'entity_te... | [{'entity_text': 'Volkswagen', 'entity_label': 'ORG'}, {'entity_text': 'Germany', 'entity_label': 'LOC'}, {'entity_te... | 3 | 0 | 0 | True |
| doc-022 | [{'entity_text': 'Ahmed Hassan', 'entity_label': 'PER'}, {'entity_text': 'Cairo University', 'entity_label': 'ORG'}] | [{'entity_text': 'Ahmed Hassan', 'entity_label': 'PER'}, {'entity_text': 'Cairo University', 'entity_label': 'ORG'}] | 2 | 0 | 0 | True |
| doc-023 | [{'entity_text': 'Goldman Sachs', 'entity_label': 'ORG'}, {'entity_text': 'JP Morgan', 'entity_label': 'ORG'}, {'enti... | [{'entity_text': 'Goldman Sachs', 'entity_label': 'ORG'}, {'entity_text': 'JP Morgan', 'entity_label': 'ORG'}, {'enti... | 3 | 0 | 0 | True |
| doc-024 | [{'entity_text': 'Olivia Brown', 'entity_label': 'PER'}, {'entity_text': 'Pfizer', 'entity_label': 'ORG'}, {'entity_t... | [{'entity_text': 'Olivia Brown', 'entity_label': 'PER'}, {'entity_text': 'Pfizer', 'entity_label': 'ORG'}, {'entity_t... | 3 | 0 | 0 | True |
| doc-025 | [{'entity_text': 'Florida', 'entity_label': 'LOC'}, {'entity_text': 'Cuba', 'entity_label': 'LOC'}] | [{'entity_text': 'Florida', 'entity_label': 'LOC'}, {'entity_text': 'Cuba', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-026 | [{'entity_text': 'Spotify', 'entity_label': 'ORG'}, {'entity_text': 'Stockholm', 'entity_label': 'LOC'}] | [{'entity_text': 'Spotify', 'entity_label': 'ORG'}, {'entity_text': 'Stockholm', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-027 | [{'entity_text': 'Hiroshi Tanaka', 'entity_label': 'PER'}, {'entity_text': 'Sony', 'entity_label': 'ORG'}, {'entity_t... | [{'entity_text': 'Hiroshi Tanaka', 'entity_label': 'PER'}, {'entity_text': 'Sony', 'entity_label': 'ORG'}, {'entity_t... | 3 | 0 | 0 | True |
| doc-028 | [{'entity_text': 'Walmart', 'entity_label': 'ORG'}, {'entity_text': 'Canada', 'entity_label': 'LOC'}] | [{'entity_text': 'Walmart', 'entity_label': 'ORG'}, {'entity_text': 'Canada', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-029 | [{'entity_text': 'Disney', 'entity_label': 'ORG'}, {'entity_text': 'Orlando', 'entity_label': 'LOC'}] | [{'entity_text': 'Disney', 'entity_label': 'ORG'}, {'entity_text': 'Orlando', 'entity_label': 'LOC'}] | 2 | 0 | 0 | True |
| doc-030 | [{'entity_text': 'Naomi Foster', 'entity_label': 'PER'}, {'entity_text': 'Stanford', 'entity_label': 'ORG'}, {'entity... | [{'entity_text': 'Naomi Foster', 'entity_label': 'PER'}, {'entity_text': 'Stanford', 'entity_label': 'ORG'}, {'entity... | 3 | 0 | 0 | True |

### KG /kg/query

| question_id | gold | prediction | excluded | match |
| --- | --- | --- | --- | --- |
| kg-001 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) WHERE r.neighborhood = 'North End' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) WHERE r.neighborhood = 'North End' RETURN r.name | False | True |
| kg-002 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Seafood'}) RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Seafood'}) RETURN r.name | False | True |
| kg-003 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Thai'}) RETURN DISTINCT r.neighborhood | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Thai'}) RETURN DISTINCT r.neighborhood | False | True |
| kg-004 | MATCH (r:Restaurant) WHERE r.rating > 4.5 RETURN r.name ORDER BY r.rating DESC | MATCH (r:Restaurant) WHERE r.rating > 4.5 RETURN r.name ORDER BY r.rating DESC | False | True |
| kg-005 | MATCH (r:Restaurant {name: 'Acme Bistro'})-[:SERVES]->(c:Cuisine) RETURN c.name | MATCH (r:Restaurant {name: 'Acme Bistro'})-[:SERVES]->(c:Cuisine) RETURN c.name | False | True |
| kg-006 | MATCH (r:Restaurant) WHERE r.neighborhood = 'Back Bay' RETURN r.name | MATCH (r:Restaurant) WHERE r.neighborhood = 'Back Bay' RETURN r.name | False | True |
| kg-007 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Mexican'}) RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Mexican'}) RETURN r.name | False | True |
| kg-008 | MATCH (r:Restaurant) WHERE r.price_tier = '$$' RETURN r.name | MATCH (r:Restaurant) WHERE r.price_tier = '$$' RETURN r.name | False | True |
| kg-009 | MATCH (r:Restaurant) RETURN r.name ORDER BY r.rating DESC LIMIT 10 | MATCH (r:Restaurant) RETURN r.name ORDER BY r.rating DESC LIMIT 10 | False | True |
| kg-010 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Chinese'}) WHERE r.neighborhood = 'Chinatown' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Chinese'}) WHERE r.neighborhood = 'Chinatown' RETURN r.name | False | True |
| kg-011 | MATCH (r:Restaurant) WHERE r.open_late = true RETURN r.name | MATCH (r:Restaurant) WHERE r.open_late = true RETURN r.name | False | True |
| kg-012 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Vegetarian'}) WHERE r.neighborhood = 'Cambridge' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Vegetarian'}) WHERE r.neighborhood = 'Cambridge' RETURN r.name | False | True |
| kg-013 | MATCH (r:Restaurant) WITH r.neighborhood AS hood, count(*) AS n RETURN hood ORDER BY n DESC LIMIT 5 | MATCH (r:Restaurant) WITH r.neighborhood AS hood, count(*) AS n RETURN hood ORDER BY n DESC LIMIT 5 | False | True |
| kg-014 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Japanese'}) WHERE r.rating > 4.0 RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Japanese'}) WHERE r.rating > 4.0 RETURN r.name | False | True |
| kg-015 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Pizza'}) WHERE r.neighborhood = 'Beacon Hill' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Pizza'}) WHERE r.neighborhood = 'Beacon Hill' RETURN r.name | False | True |
| kg-016 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'French'}) RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'French'}) RETURN r.name | False | True |
| kg-017 | MATCH (r:Restaurant) RETURN avg(r.rating) | MATCH (r:Restaurant) RETURN avg(r.rating) | False | True |
| kg-018 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Indian'}) WHERE r.neighborhood = 'Cambridge' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Indian'}) WHERE r.neighborhood = 'Cambridge' RETURN r.name | False | True |
| kg-019 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) MATCH (r)-[:SERVES]->(:Cuisine {name: 'Mediterranean'}) ... | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) MATCH (r)-[:SERVES]->(:Cuisine {name: 'Mediterranean'}) ... | False | True |
| kg-020 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'BBQ'}) RETURN DISTINCT r.neighborhood | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'BBQ'}) RETURN DISTINCT r.neighborhood | False | True |
| kg-021 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Korean'}) WHERE r.neighborhood = 'Allston' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Korean'}) WHERE r.neighborhood = 'Allston' RETURN r.name | False | True |
| kg-022 | MATCH (r:Restaurant) WHERE r.outdoor_seating = true RETURN r.name | MATCH (r:Restaurant) WHERE r.outdoor_seating = true RETURN r.name | False | True |
| kg-023 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) RETURN avg(r.avg_entree_price) | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) RETURN avg(r.avg_entree_price) | False | True |
| kg-024 | MATCH (c:Chef {name: 'Maria Garcia'})-[:CHEF_AT]->(r:Restaurant) RETURN r.name | MATCH (c:Chef {name: 'Maria Garcia'})-[:CHEF_AT]->(r:Restaurant) RETURN r.name | False | True |
| kg-025 | MATCH (r:Restaurant) WHERE r.opened_year >= 2025 RETURN r.name | UnsupportedQueryError | True | False |

### RAG /rag/answer

| question_id | gold | prediction | declined | grounded |
| --- | --- | --- | --- | --- |
| rag-001 | ['chunk-italian-northend-1', 'chunk-italian-northend-2'] | [{'chunk_id': 'chunk-italian-northend-1'}, {'chunk_id': 'chunk-italian-northend-2'}] | False | True |
| rag-002 | ['chunk-seafood-1', 'chunk-waterfront-1'] | [{'chunk_id': 'chunk-seafood-1'}, {'chunk_id': 'chunk-waterfront-1'}] | False | True |
| rag-003 | ['chunk-thai-allston-1'] | [{'chunk_id': 'chunk-thai-allston-1'}] | False | True |
| rag-004 | ['chunk-brunch-cambridge-1', 'chunk-brunch-cambridge-2'] | [{'chunk_id': 'chunk-brunch-cambridge-1'}, {'chunk_id': 'chunk-brunch-cambridge-2'}] | False | True |
| rag-005 | ['chunk-pizza-bh-1'] | [{'chunk_id': 'chunk-pizza-bh-1'}] | False | True |
| rag-006 | ['chunk-veg-mit-1'] | [{'chunk_id': 'chunk-veg-mit-1'}] | False | True |
| rag-007 | ['chunk-tapas-1'] | [{'chunk_id': 'chunk-tapas-1'}] | False | True |
| rag-008 | ['chunk-ramen-bb-1'] | [{'chunk_id': 'chunk-ramen-bb-1'}] | False | True |
| rag-009 | ['chunk-mexican-jp-1'] | [{'chunk_id': 'chunk-mexican-jp-1'}] | False | True |
| rag-010 | ['chunk-ethiopian-1'] | [{'chunk_id': 'chunk-ethiopian-1'}] | False | True |
| rag-011 | ['chunk-kbbq-allston-1'] | [{'chunk_id': 'chunk-kbbq-allston-1'}] | False | True |
| rag-012 | ['chunk-late-chinatown-1'] | [{'chunk_id': 'chunk-late-chinatown-1'}] | False | True |
| rag-013 | ['chunk-brunch-downtown-1'] | [{'chunk_id': 'chunk-brunch-downtown-1'}] | False | True |
| rag-014 | ['chunk-greek-brookline-1'] | [{'chunk_id': 'chunk-greek-brookline-1'}] | False | True |
| rag-015 | ['chunk-icecream-1'] | [{'chunk_id': 'chunk-icecream-1'}] | False | True |
| rag-016 | ['chunk-finedining-1', 'chunk-finedining-2'] | [{'chunk_id': 'chunk-finedining-1'}, {'chunk_id': 'chunk-finedining-2'}] | False | True |
| rag-017 | ['chunk-vegan-cam-1'] | [{'chunk_id': 'chunk-vegan-cam-1'}] | False | True |
| rag-018 | ['chunk-burgers-som-1'] | [{'chunk_id': 'chunk-burgers-som-1'}] | False | True |
| rag-019 | ['chunk-dimsum-1'] | [{'chunk_id': 'chunk-dimsum-1'}] | False | True |
| rag-020 | ['chunk-fenway-family-1'] | [{'chunk_id': 'chunk-fenway-family-1'}] | False | True |

## Methodologies

### NER /extract Methodology

NER F1 evaluation harness for the M11 Integration.

Methodology (NER F1 -- token-level entity exact-match):

Filter the predictions to the document_ids present in the gold fixture
(`data/ner_conll30.json`); discard predictions for any other document_id. An
entity is a true positive (TP) iff a gold entity with the same `entity_text`
AND the same `entity_label` exists in the same `document_id` (string-equality
on `entity_text`; string-equality on `entity_label`; whitespace is not
normalized -- the M6 NER pipeline already returns trimmed entity text). An
entity in predictions with no matching gold entity is a false positive (FP).
A gold entity with no matching prediction is a false negative (FN). Compute
precision = TP / (TP + FP), recall = TP / (TP + FN), F1 = 2*P*R / (P + R).
Aggregate micro-averaged across documents -- sum TPs / FPs / FNs across all 30
documents, then compute. Threshold floor: F1 >= 0.65. NaN handling: if
TP + FP = 0, precision is 0; if TP + FN = 0, recall is 0; if both are 0, F1
is 0 (not NaN -- the report writes `0.0`, not `nan`).

This methodology paragraph appears verbatim in the integration spec, the
learner Integration Task page, and this docstring -- per the Evaluation
Methodology Rule.

### KG /kg/query Methodology

NL -> Cypher exact-match evaluation harness for the M11 Integration.

Methodology (NL -> Cypher exact-match -- post-normalization string equality):

Filter predictions to the question_ids in the gold fixture
(`data/kg_questions.json`). Normalize both predicted Cypher and gold Cypher
using `re.sub(r"\s+", " ", s).strip()` (whitespace collapse + leading/trailing
strip), then uppercase the seven Cypher keywords MATCH, RETURN, WHERE,
OPTIONAL, WITH, LIMIT, ORDER BY in both strings using case-insensitive
substitution. Exact-match = the normalized predicted string equals the
normalized gold string. Aggregate as fraction of questions where exact-match
is True. Exclude from the denominator any question for which the `/kg/query`
endpoint returned HTTP 422 with `UnsupportedQueryError` (the W9B mapper's
documented "not supported by the bounded schema" response). Threshold floor:
exact-match >= 0.80. Tie-breaking: not applicable (the comparison is binary).

This methodology paragraph appears verbatim in the integration spec, the
learner Integration Task page, and this docstring -- per the Evaluation
Methodology Rule.

### RAG /rag/answer Methodology

RAG grounding-rate evaluation harness for the M11 Integration.

Methodology (RAG grounding rate -- citation-resolves-to-retrieved-chunk):

Filter to the question_ids in the gold fixture (`data/rag_questions.json`).
For each question: (i) call POST /rag/answer; (ii) read the candidate set
from the response's `retrieved` field (each entry carries a `chunk_id`).
A response is grounded iff (a) `response.citations` has length >= 1, AND
(b) every `chunk_id` in `response.citations` is in the candidate set for
the same question. Decline-exclusion: if
`response.answer` is exactly the canonical decline string (case-sensitive,
punctuation-sensitive, exact match against "I cannot answer this from the
available sources."), the question is excluded from the denominator (counted
as "declined", not "ungrounded"). Aggregate as grounding rate = grounded /
(total - declined). Threshold floor: grounding rate >= 0.85. Edge case: if
every question declines, the denominator is 0; the report writes `0.0 (all
declined)` rather than dividing by zero.

This methodology paragraph appears verbatim in the integration spec, the
learner Integration Task page, and this docstring -- per the Evaluation
Methodology Rule.

## Sample Failures

When fewer than three failures are observed, the table is filled with reviewed passing cases so the report still shows gold versus predicted side-by-side.

### NER

| document_id | gold | predicted |
| --- | --- | --- |
| doc-001 | [{'entity_text': 'Acme Corp', 'entity_label': 'ORG'}, {'entity_text': 'Globex', 'entity_label': 'ORG'}, {'entity_text... | [{'entity_text': 'Acme Corp', 'entity_label': 'ORG'}, {'entity_text': 'Globex', 'entity_label': 'ORG'}, {'entity_text... |
| doc-002 | [{'entity_text': 'Jane Smith', 'entity_label': 'PER'}, {'entity_text': 'OpenAI', 'entity_label': 'ORG'}, {'entity_tex... | [{'entity_text': 'Jane Smith', 'entity_label': 'PER'}, {'entity_text': 'OpenAI', 'entity_label': 'ORG'}, {'entity_tex... |
| doc-003 | [{'entity_text': 'Berlin', 'entity_label': 'LOC'}] | [{'entity_text': 'Berlin', 'entity_label': 'LOC'}] |

### KG

| question_id | gold | predicted |
| --- | --- | --- |
| kg-025 | MATCH (r:Restaurant) WHERE r.opened_year >= 2025 RETURN r.name | UnsupportedQueryError |
| kg-001 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) WHERE r.neighborhood = 'North End' RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Italian'}) WHERE r.neighborhood = 'North End' RETURN r.name |
| kg-002 | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Seafood'}) RETURN r.name | MATCH (r:Restaurant)-[:SERVES]->(:Cuisine {name: 'Seafood'}) RETURN r.name |

### RAG

| question_id | gold | predicted |
| --- | --- | --- |
| rag-001 | ['chunk-italian-northend-1', 'chunk-italian-northend-2'] | [{'chunk_id': 'chunk-italian-northend-1'}, {'chunk_id': 'chunk-italian-northend-2'}] |
| rag-002 | ['chunk-seafood-1', 'chunk-waterfront-1'] | [{'chunk_id': 'chunk-seafood-1'}, {'chunk_id': 'chunk-waterfront-1'}] |
| rag-003 | ['chunk-thai-allston-1'] | [{'chunk_id': 'chunk-thai-allston-1'}] |

## Derived /metrics Signals

| endpoint | p95 latency | error rate | request count |
| --- | --- | --- | --- |
| /extract | 0.0049 | 0.0000 | 30 |
| /kg/query | 0.0049 | 0.0400 | 25 |
| /rag/answer | 0.0047 | 0.0000 | 20 |

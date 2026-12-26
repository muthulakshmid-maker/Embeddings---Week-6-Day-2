
## HNSW Index Performance Analysis

### Index
Created an HNSW index using:
- Column: embedding
- Operator class: vector_cosine_ops

### EXPLAIN ANALYZE Results

| Method | Execution Time |
|---|---:|
| Sequential Scan | 0.407 ms |
| HNSW Index Scan | 0.701 ms |

### Observation
The HNSW index was successfully used by PostgreSQL.
However, the index scan was slower for this small dataset
of 20 documents because of index traversal overhead.

HNSW is more beneficial for larger vector datasets.

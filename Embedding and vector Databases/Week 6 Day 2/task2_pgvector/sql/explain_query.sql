
-- Analyze cosine similarity search
EXPLAIN ANALYZE
SELECT
    id,
    content,
    category
FROM documents
ORDER BY embedding <=> (
    SELECT embedding
    FROM documents
    WHERE id = 1
)
LIMIT 3;


-- 1. Cosine distance
SELECT
    id,
    content,
    embedding <=> (
        SELECT embedding FROM documents WHERE id = 1
    ) AS cosine_distance
FROM documents
ORDER BY cosine_distance
LIMIT 3;


-- 2. L2 (Euclidean) distance
SELECT
    id,
    content,
    embedding <-> (
        SELECT embedding FROM documents WHERE id = 1
    ) AS l2_distance
FROM documents
ORDER BY l2_distance
LIMIT 3;


-- 3. Negative inner product
SELECT
    id,
    content,
    embedding <#> (
        SELECT embedding FROM documents WHERE id = 1
    ) AS negative_inner_product
FROM documents
ORDER BY negative_inner_product
LIMIT 3;

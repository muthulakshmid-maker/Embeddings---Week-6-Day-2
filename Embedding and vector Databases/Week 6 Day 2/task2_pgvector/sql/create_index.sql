
-- Create an HNSW index for cosine similarity
CREATE INDEX IF NOT EXISTS documents_embedding_hnsw_idx
ON documents
USING hnsw (embedding vector_cosine_ops);

-- Verify the index
SELECT indexname, indexdef
FROM pg_indexes
WHERE tablename = 'documents';

from database import get_connection
from embeddings import generate_embedding


def search_documents(
    query_text: str,
    category: str | None = None,
) -> None:
    """Find the three most similar documents, optionally by category."""
    query_embedding = generate_embedding(
        query_text,
        task_type="RETRIEVAL_QUERY",
    )

    vector = str(query_embedding)
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            if category:
                cursor.execute(
                    """
                    SELECT id, content, category,
                           embedding <=> %s::vector AS cosine_distance
                    FROM documents
                    WHERE category = %s
                    ORDER BY embedding <=> %s::vector
                    LIMIT 3;
                    """,
                    (vector, category, vector),
                )
            else:
                cursor.execute(
                    """
                    SELECT id, content, category,
                           embedding <=> %s::vector AS cosine_distance
                    FROM documents
                    ORDER BY embedding <=> %s::vector
                    LIMIT 3;
                    """,
                    (vector, vector),
                )

            results = cursor.fetchall()

        print(f"\nQuery: {query_text}")
        print(f"Category filter: {category or 'All categories'}")

        for row in results:
            print(f"\nID: {row[0]}")
            print(f"Content: {row[1]}")
            print(f"Category: {row[2]}")
            print(f"Cosine distance: {row[3]:.4f}")

    finally:
        connection.close()


if __name__ == "__main__":
    search_documents(
        "How can I learn programming?",
        category="technology",
    )

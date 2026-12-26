from database import get_connection
from embeddings import generate_all_embeddings


def insert_documents():
    """Generate embeddings and insert documents into PostgreSQL."""
    documents = generate_all_embeddings()

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            for document in documents:
                cursor.execute(
                    """
                    INSERT INTO documents (content, category, embedding)
                    VALUES (%s, %s, %s::vector)
                    """,
                    (
                        document["content"],
                        document["category"],
                        str(document["embedding"]),
                    ),
                )

        connection.commit()
        print(f"Successfully inserted {len(documents)} documents!")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    insert_documents()

from qdrant_client import QdrantClient, models

QDRANT_URL = "http://localhost:6333"
COLLECTION_NAME = "week6_documents"
VECTOR_SIZE = 384

client = QdrantClient(url=QDRANT_URL)


def create_collection():
    """Create the Qdrant collection if it does not already exist."""

    if client.collection_exists(COLLECTION_NAME):
        print(f"Collection '{COLLECTION_NAME}' already exists.")
        return

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            size=VECTOR_SIZE,
            distance=models.Distance.COSINE,
        ),
    )

    print(f"Collection '{COLLECTION_NAME}' created successfully.")


def create_payload_index():
    """Create an index on the category payload field."""

    client.create_payload_index(
        collection_name=COLLECTION_NAME,
        field_name="category",
        field_schema=models.PayloadSchemaType.KEYWORD,
    )

    print("Payload index on 'category' created successfully.")


if __name__ == "__main__":
    create_collection()

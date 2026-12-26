from qdrant_client.models import (
    FieldCondition,
    Filter,
    MatchValue,
    PointStruct,
    Range,
)

from task3_qdrant.app.embeddings import generate_embedding
from task3_qdrant.app.qdrant_db import (
    COLLECTION_NAME,
    client,
    create_collection,
    create_payload_index,
)

documents = [
    {
        "id": i,
        "text": text,
        "source": f"document_{i}.pdf",
        "page": (i % 5) + 1,
        "category": category,
    }
    for i, (text, category) in enumerate(
        [
            ("Employee onboarding and HR policies", "HR"),
            ("Recruitment and interview guidelines", "HR"),
            ("Employee leave and attendance policy", "HR"),
            ("Performance review and appraisal process", "HR"),
            ("Workplace safety and employee benefits", "HR"),
            ("Python programming fundamentals", "Technology"),
            ("Machine learning model training", "Technology"),
            ("Cloud computing architecture", "Technology"),
            ("Database indexing and optimization", "Technology"),
            ("Cybersecurity best practices", "Technology"),
            ("Healthy eating and balanced nutrition", "Health"),
            ("Daily exercise and physical fitness", "Health"),
            ("Mental wellness and stress management", "Health"),
            ("Sleep quality and healthy habits", "Health"),
            ("Preventive healthcare guidelines", "Health"),
            ("Personal budgeting and savings", "Finance"),
            ("Investment risk and portfolio management", "Finance"),
            ("Understanding financial statements", "Finance"),
            ("Banking and digital payment systems", "Finance"),
            ("Retirement planning strategies", "Finance"),
            ("Online learning and education platforms", "Education"),
            ("Student assessment and evaluation", "Education"),
            ("Classroom teaching methodologies", "Education"),
            ("Digital literacy for students", "Education"),
            ("Curriculum design and development", "Education"),
            ("Renewable energy and sustainability", "Environment"),
            ("Climate change and global warming", "Environment"),
            ("Water conservation strategies", "Environment"),
            ("Waste management and recycling", "Environment"),
            ("Biodiversity and ecosystem protection", "Environment"),
        ],
        start=1,
    )
]


def upload_documents():
    create_collection()

    points = []

    for document in documents:
        vector = generate_embedding(
            document["text"],
            task_type="RETRIEVAL_DOCUMENT",
        )

        points.append(
            PointStruct(
                id=document["id"],
                vector=vector,
                payload={
                    "text": document["text"],
                    "source": document["source"],
                    "page": document["page"],
                    "category": document["category"],
                },
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
    )

    print(f"Uploaded {len(points)} documents successfully.")


def search_documents(query: str, limit: int = 5):
    """Search Qdrant using a Gemini query embedding."""

    query_vector = generate_embedding(
        query,
        task_type="RETRIEVAL_QUERY",
    )

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit,
        with_payload=True,
    ).points

    print(f"\nSearch query: {query}")
    print("-" * 60)

    for point in results:
        print("ID:", point.id)
        print("Score:", round(point.score, 4))
        print("Payload:", point.payload)
        print("-" * 60)


def filtered_search(category: str, minimum_page: int):
    """Search documents using category and page filters."""

    query = "employee policies and workplace information"

    query_vector = generate_embedding(
        query,
        task_type="RETRIEVAL_QUERY",
    )

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        query_filter=Filter(
            must=[
                FieldCondition(
                    key="category",
                    match=MatchValue(value=category),
                ),
                FieldCondition(
                    key="page",
                    range=Range(gte=minimum_page),
                ),
            ]
        ),
        limit=10,
        with_payload=True,
    ).points

    print(f"\nFiltered search: category={category}, page>={minimum_page}")
    print("-" * 60)

    for point in results:
        print("ID:", point.id)
        print("Score:", round(point.score, 4))
        print("Payload:", point.payload)
        print("-" * 60)


def test_reupsert():
    """Update existing points without increasing collection count."""

    before_count = client.count(
        collection_name=COLLECTION_NAME,
        exact=True,
    ).count

    print("Count before re-upsert:", before_count)

    updated_points = []

    for document in documents[:3]:
        updated_text = document["text"] + " - Updated version"

        vector = generate_embedding(
            updated_text,
            task_type="RETRIEVAL_DOCUMENT",
        )

        updated_points.append(
            PointStruct(
                id=document["id"],
                vector=vector,
                payload={
                    "text": updated_text,
                    "source": document["source"],
                    "page": document["page"],
                    "category": document["category"],
                },
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=updated_points,
    )

    after_count = client.count(
        collection_name=COLLECTION_NAME,
        exact=True,
    ).count

    print("Count after re-upsert:", after_count)
    print("Existing points updated:", before_count == after_count)


def delete_by_category(category: str):
    """Delete all points matching a category filter."""

    before_count = client.count(
        collection_name=COLLECTION_NAME,
        exact=True,
    ).count

    print("Count before deletion:", before_count)

    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=Filter(
            must=[
                FieldCondition(
                    key="category",
                    match=MatchValue(value=category),
                )
            ]
        ),
    )

    after_count = client.count(
        collection_name=COLLECTION_NAME,
        exact=True,
    ).count

    print(f"Count after deleting category '{category}':", after_count)
    print("Points deleted:", before_count - after_count)


if __name__ == "__main__":
    create_payload_index()

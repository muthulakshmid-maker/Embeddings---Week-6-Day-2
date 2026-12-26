import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-embedding-001"
DIMENSIONS = 384

DOCUMENTS = [
    {
        "content": "Python is a popular programming language used for data science.",
        "category": "technology",
    },
    {
        "content": "Machine learning helps computers learn from data.",
        "category": "technology",
    },
    {
        "content": "Artificial intelligence is transforming modern industries.",
        "category": "technology",
    },
    {
        "content": "Cloud computing provides scalable computing resources.",
        "category": "technology",
    },
    {
        "content": "Cybersecurity protects computer systems from digital attacks.",
        "category": "technology",
    },
    {"content": "A balanced diet supports good physical health.", "category": "health"},
    {
        "content": "Regular exercise improves cardiovascular fitness.",
        "category": "health",
    },
    {
        "content": "Drinking enough water helps maintain hydration.",
        "category": "health",
    },
    {
        "content": "Adequate sleep is important for mental well-being.",
        "category": "health",
    },
    {"content": "Meditation can help reduce everyday stress.", "category": "health"},
    {
        "content": "Saving money regularly helps build financial security.",
        "category": "finance",
    },
    {
        "content": "Stock markets allow investors to buy company shares.",
        "category": "finance",
    },
    {
        "content": "Budgeting helps individuals manage monthly expenses.",
        "category": "finance",
    },
    {
        "content": "Compound interest increases savings over time.",
        "category": "finance",
    },
    {"content": "Diversification helps manage investment risk.", "category": "finance"},
    {
        "content": "Reading books improves knowledge and vocabulary.",
        "category": "education",
    },
    {
        "content": "Online courses make education accessible worldwide.",
        "category": "education",
    },
    {
        "content": "Learning mathematics develops problem-solving skills.",
        "category": "education",
    },
    {
        "content": "Scientific research expands human understanding.",
        "category": "education",
    },
    {
        "content": "Students benefit from consistent study habits.",
        "category": "education",
    },
]


def generate_embedding(
    text: str,
    task_type: str = "RETRIEVAL_DOCUMENT",
) -> list[float]:
    response = client.models.embed_content(
        model=MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=DIMENSIONS,
        ),
    )

    if response.embeddings is None or len(response.embeddings) == 0:
        raise ValueError("Gemini returned no embeddings.")

    values = response.embeddings[0].values

    if values is None:
        raise ValueError("Gemini returned no embedding values.")

    embedding: list[float] = [float(value) for value in values]

    if len(embedding) != DIMENSIONS:
        raise ValueError(f"Expected {DIMENSIONS} dimensions, got {len(embedding)}")

    return embedding


def generate_all_embeddings() -> list[dict]:
    """Generate embeddings for all 20 documents."""
    results = []

    for index, document in enumerate(DOCUMENTS, start=1):
        embedding = generate_embedding(
            document["content"],
            task_type="RETRIEVAL_DOCUMENT",
        )

        results.append(
            {
                "id": index,
                "content": document["content"],
                "category": document["category"],
                "embedding": embedding,
            }
        )

        print(f"Generated embedding {index}/20 ({len(embedding)} dimensions)")

    return results

    if len(embedding) != DIMENSIONS:
        raise ValueError(f"Expected {DIMENSIONS} dimensions, got {len(embedding)}")

    return embedding


if __name__ == "__main__":
    print("Starting Gemini embedding generation...")

    embeddings = generate_all_embeddings()

    print(f"\nSuccessfully generated {len(embeddings)} embeddings.")

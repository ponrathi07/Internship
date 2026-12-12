
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from chunking import load_documents, create_chunks


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env file")


client = genai.Client(api_key=API_KEY)

EMBEDDING_MODEL = "gemini-embedding-001"


def generate_embeddings(texts, task_type):
    if not texts:
        return []

    result = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=texts,
        config=types.EmbedContentConfig(
            task_type=task_type
        )
    )

    embeddings = [
        embedding.values
        for embedding in result.embeddings
    ]

    return embeddings


def embed_documents(chunks):
    texts = [
        chunk["content"]
        for chunk in chunks
    ]

    return generate_embeddings(
        texts,
        "RETRIEVAL_DOCUMENT"
    )


def embed_question(question):
    embeddings = generate_embeddings(
        [question],
        "RETRIEVAL_QUERY"
    )

    return embeddings[0]


if __name__ == "__main__":

    documents = load_documents()
    chunks = create_chunks(documents)

    print("\nGENERATING DOCUMENT EMBEDDINGS")

    embeddings = embed_documents(chunks)

    print("Total chunks:", len(chunks))
    print("Total embeddings:", len(embeddings))

    if embeddings:
        print("Embedding dimensions:", len(embeddings[0]))
        print("First 5 values:", embeddings[0][:5])

    print("\nEmbedding generation completed!")

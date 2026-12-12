
import numpy as np

from embeddings import embed_documents, embed_question


class VectorStore:

    def __init__(self):
        self.chunks = []
        self.embeddings = []

    def add_documents(self, chunks):

        if not chunks:
            print("No document chunks available.")
            return

        vectors = embed_documents(chunks)

        self.chunks.extend(chunks)
        self.embeddings.extend(vectors)

        print(f"Added {len(chunks)} chunks to vector store.")

    def cosine_similarity(self, vector1, vector2):

        vector1 = np.array(vector1)
        vector2 = np.array(vector2)

        norm1 = np.linalg.norm(vector1)
        norm2 = np.linalg.norm(vector2)

        if norm1 == 0 or norm2 == 0:
            return 0.0

        similarity = np.dot(vector1, vector2) / (norm1 * norm2)

        return float(similarity)

    def search(self, question, top_k=3):

        if not self.chunks:
            return []

        question_embedding = embed_question(question)

        scores = []

        for index, document_embedding in enumerate(self.embeddings):

            similarity = self.cosine_similarity(
                question_embedding,
                document_embedding
            )

            scores.append({
                "filename": self.chunks[index]["filename"],
                "content": self.chunks[index]["content"],
                "similarity": similarity
            })

        scores.sort(
            key=lambda item: item["similarity"],
            reverse=True
        )

        return scores[:top_k]


if __name__ == "__main__":

    from document_loader import load_documents
    from chunking import create_chunks

    documents = load_documents()
    chunks = create_chunks(documents)

    store = VectorStore()

    store.add_documents(chunks)

    question = "What is the minimum attendance required?"

    print("\nSEARCHING DOCUMENTS")
    print("-------------------")
    print("Question:", question)

    results = store.search(question)

    for result in results:
        print("\nSource:", result["filename"])
        print("Similarity:", round(result["similarity"], 4))
        print("Content:", result["content"])

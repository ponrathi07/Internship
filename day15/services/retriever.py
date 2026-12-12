
from document_loader import load_documents
from chunking import create_chunks
from vector_store import VectorStore


class DocumentRetriever:

    def __init__(self):
        print("Initializing document retriever...")

        documents = load_documents()
        chunks = create_chunks(documents)

        self.vector_store = VectorStore()
        self.vector_store.add_documents(chunks)

        print("Document retriever initialized!")

    def retrieve(self, question, top_k=3):
        results = self.vector_store.search(
            question,
            top_k=top_k
        )

        return results

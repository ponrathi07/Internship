
from document_loader import load_documents


CHUNK_SIZE = 100
CHUNK_OVERLAP = 20


def split_into_chunks(text, filename):
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + CHUNK_SIZE

        chunk_text = " ".join(words[start:end])

        if chunk_text.strip():
            chunks.append({
                "filename": filename,
                "content": chunk_text
            })

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def create_chunks(documents):
    all_chunks = []

    for document in documents:
        filename = document["filename"]
        content = document["content"]

        chunks = split_into_chunks(content, filename)

        all_chunks.extend(chunks)

    return all_chunks


if __name__ == "__main__":
    documents = load_documents()

    chunks = create_chunks(documents)

    print("\nDOCUMENT CHUNKING RESULTS")
    print("-------------------------")
    print("Total documents:", len(documents))
    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks):
        print(f"\nChunk {index + 1}")
        print("Source:", chunk["filename"])
        print("Content:", chunk["content"])

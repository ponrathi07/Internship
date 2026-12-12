
from pathlib import Path
from pypdf import PdfReader


DOCUMENT_FOLDER = Path("documents")

SUPPORTED_FORMATS = [".txt", ".pdf", ".md"]


def load_text_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def load_pdf_file(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def load_documents():
    documents = []

    DOCUMENT_FOLDER.mkdir(exist_ok=True)

    for file_path in DOCUMENT_FOLDER.iterdir():

        if file_path.suffix.lower() not in SUPPORTED_FORMATS:
            continue

        try:
            if file_path.suffix.lower() == ".pdf":
                content = load_pdf_file(file_path)
            else:
                content = load_text_file(file_path)

            if content.strip():
                documents.append({
                    "filename": file_path.name,
                    "content": content
                })

                print(f"Loaded: {file_path.name}")

        except Exception as error:
            print(f"Error loading {file_path.name}: {error}")

    return documents


if __name__ == "__main__":
    loaded_documents = load_documents()

    print("\nDOCUMENT LOADING RESULTS")
    print("------------------------")
    print("Total documents:", len(loaded_documents))

    for document in loaded_documents:
        print("\nFilename:", document["filename"])
        print("Content preview:", document["content"][:100])


from document_loader import load_documents


CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


def split_into_chunks(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks


def create_document_chunks():
    documents = load_documents()
    all_chunks = []

    for document in documents:
        chunks = split_into_chunks(document["content"])

        for index, chunk in enumerate(chunks):
            all_chunks.append({
                "source": document["source"],
                "chunk_id": index,
                "text": chunk
            })

    return all_chunks


if __name__ == "__main__":
    chunks = create_document_chunks()

    print(f"Total chunks created: {len(chunks)}")

    for chunk in chunks:
        print(f"\nSource: {chunk['source']}")
        print(f"Chunk ID: {chunk['chunk_id']}")
        print(f"Text: {chunk['text']}")
        print("-" * 50)


import json
from pathlib import Path

from databricks.sdk import WorkspaceClient
from document_chunker import create_document_chunks


MODEL_ENDPOINT = "databricks-gte-large-en"

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = PROJECT_ROOT / "knowledge_base" / "embedded_chunks.json"


def generate_embeddings():
    workspace = WorkspaceClient(profile="free-edition")
    chunks = create_document_chunks()

    embedded_chunks = []

    for chunk in chunks:
        response = workspace.serving_endpoints.query(
            name=MODEL_ENDPOINT,
            input=chunk["text"]
        )

        embedding = response.data[0].embedding

        embedded_chunks.append({
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
            "embedding": embedding
        })

        print(
            f"Embedded: {chunk['source']} "
            f"| Chunk: {chunk['chunk_id']} "
            f"| Dimensions: {len(embedding)}"
        )

    OUTPUT_FILE.write_text(
        json.dumps(embedded_chunks, indent=2),
        encoding="utf-8"
    )

    print(f"\nTotal embedded chunks: {len(embedded_chunks)}")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_embeddings()


from pathlib import Path


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Knowledge base directory
KNOWLEDGE_BASE = PROJECT_ROOT / "knowledge_base"


def load_documents():
    documents = []

    for file_path in KNOWLEDGE_BASE.glob("*.md"):
        content = file_path.read_text(encoding="utf-8")

        documents.append({
            "source": file_path.name,
            "content": content
        })

    return documents


if __name__ == "__main__":
    documents = load_documents()

    print(f"Documents loaded: {len(documents)}")

    for document in documents:
        print(f"\nSource: {document['source']}")
        print(document["content"])
        print("-" * 50)

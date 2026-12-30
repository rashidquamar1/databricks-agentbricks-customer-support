
"""Search the customer-support knowledge base using Databricks AI Search."""

from databricks.sdk import WorkspaceClient
from langchain_core.tools import tool


@tool
def search_knowledge_base(question: str) -> str:
    """Search customer-support documents for information relevant to the user's question."""

    workspace = WorkspaceClient(profile="free-edition")

    results = workspace.vector_search_indexes.query_index(
        index_name="customer_support.knowledge_base.customer_support_index",
        columns=["chunk_id", "source", "text"],
        query_text=question,
        query_type="ANN",
        num_results=3,
    )

    if not results.result or not results.result.data_array:
        return "No relevant information was found in the knowledge base."

    formatted_results = []

    for row in results.result.data_array:
        chunk_id, source, text, score = row
        formatted_results.append(
            f"Source: {source}\n"
            f"Relevance score: {score:.3f}\n"
            f"Content: {text}"
        )

    return "\n\n---\n\n".join(formatted_results)

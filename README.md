# Customer Support RAG Agent using Databricks Agent Bricks

A hands-on implementation of a Retrieval-Augmented Generation (RAG) customer support agent using Databricks Agent Bricks, Databricks AI Search, Unity Catalog, LangGraph and GPT-OSS 20B.

## 1. Project Overview

This project demonstrates how to build an AI-powered customer support assistant that retrieves relevant information from a knowledge base before generating answers to customer questions.

The agent uses Retrieval-Augmented Generation (RAG) to provide context-aware answers based on customer support documentation.

The implementation was developed using **Databricks Free Edition** and tested through the local Agent Bricks development environment.

## 2. Objectives

- Build a working RAG agent using Databricks Agent Bricks.
- Create and manage a customer support knowledge base.
- Store document chunks in a Unity Catalog Delta table.
- Configure Databricks AI Search for semantic retrieval.
- Integrate AI Search with a LangGraph agent using a custom tool.
- Generate responses using GPT-OSS 20B.
- Test the complete retrieval and response-generation workflow.

## 3. Technology Stack

| Component | Technology |
|---|---|
| AI Agent Framework | Databricks Agent Bricks |
| Agent Orchestration | LangGraph |
| Programming Language | Python 3.12 |
| LLM | GPT-OSS 20B |
| Retrieval | Databricks AI Search |
| Embedding Model | databricks-gte-large-en |
| Data Storage | Delta Lake |
| Data Governance | Unity Catalog |
| Python Environment | uv |
| Version Control | Git and GitHub |

## 4. Architecture

### Knowledge Ingestion and Indexing

1. Load customer support Markdown documents.
2. Split documents into smaller text chunks.
3. Store chunks in a Unity Catalog Delta table.
4. Configure a Delta Sync AI Search index.
5. Generate embeddings using `databricks-gte-large-en`.

### Agent Execution and Retrieval

1. Customer submits a question.
2. LangGraph agent receives the question.
3. Agent invokes the custom `search_knowledge_base` tool.
4. The tool queries Databricks AI Search.
5. Relevant document chunks are returned.
6. GPT-OSS 20B generates a response using the retrieved context.
7. The response is presented to the customer.

## 5. Knowledge Base

The initial implementation uses three Markdown documents:

- `account-locked.md` – Account access and account lockout guidance.
- `payment-failure.md` – Payment failures and troubleshooting.
- `refund-policy.md` – Refund eligibility and processing information.

The documents are split into six text chunks and stored in Unity Catalog.

## 6. Databricks Resources

| Resource | Name |
|---|---|
| Catalog | `customer_support` |
| Schema | `knowledge_base` |
| Delta Table | `customer_support_chunks` |
| AI Search Endpoint | `customer-support-search` |
| AI Search Index | `customer_support_index` |
| Embedding Endpoint | `databricks-gte-large-en` |

The AI Search index uses the `text` column as its embedding source and manages embedding generation.

## 7. Custom Retrieval Tool

A custom LangChain tool was implemented:

`agent/tools/knowledge_search.py`

Tool name:

`search_knowledge_base`

The tool accepts a customer question, queries the Databricks AI Search index and returns the most relevant document chunks.

The tool is automatically discovered by the project's tool-loading mechanism.

## 8. Project Structure

```text
customer-support-agent/
│
├── agent/
│   ├── agent.py
│   ├── document_chunker.py
│   ├── document_loader.py
│   ├── embedding_generator.py
│   └── tools/
│       └── knowledge_search.py
│
├── knowledge_base/
│   ├── account-locked.md
│   ├── payment-failure.md
│   ├── refund-policy.md
│   └── embedded_chunks.json
│
├── runtime/
├── tests/
├── ui/
│
├── .env.example
├── .gitignore
├── agent.toml
├── app.yaml
├── pyproject.toml
├── uv.lock
└── README.md
```

## 9. Running the Agent Locally

Prerequisites:

- Python 3.12
- uv
- Databricks CLI
- Databricks Free Edition workspace
- Valid Databricks CLI authentication profile

Install the project dependencies and configure your local environment according to `.env.example` and the project configuration.

Start the local development server:

```powershell
agentbricks --profile free-edition dev
```

Open the local agent interface:

```text
http://localhost:8000
```

## 10. Example Test Scenarios

The agent was tested with the following customer questions:

**Payment Failure**

"Why has my payment been declined?"

**Refund Policy**

"I was charged for my order, but the order was never processed. Am I eligible for a refund?"

**Account Lockout**

"My account is locked after several failed login attempts. How can I regain access?"

These tests demonstrated the end-to-end retrieval and response-generation workflow.

## 11. Current Implementation Status

- [x] Customer support knowledge base created.
- [x] Document chunking implemented.
- [x] Unity Catalog Delta table created.
- [x] Databricks AI Search endpoint configured.
- [x] Delta Sync AI Search index created.
- [x] Embedding generation configured through AI Search.
- [x] Custom knowledge retrieval tool implemented.
- [x] LangGraph agent integrated with retrieval tool.
- [x] Local Agent Bricks development environment tested.
- [x] End-to-end customer questions tested.
- [x] Project committed to GitHub.

**Deployment status:** Local development implementation. A hosted production deployment has not been completed.

## 12. Future Enhancements

- Improve document chunking strategy.
- Expand the customer support knowledge base.
- Improve retrieval relevance and filtering.
- Strengthen response grounding and hallucination controls.
- Add automated evaluation of retrieval and answer quality.
- Explore integration with a customer database.

## 13. Learning Outcome

This project provided practical experience in building a RAG-based AI agent using Databricks Agent Bricks, Unity Catalog, Databricks AI Search and LangGraph.

It demonstrates how enterprise data can be made available to an AI agent through semantic retrieval to generate context-aware customer support responses.

---

**Project:** Customer Support RAG Agent  
**Platform:** Databricks Free Edition  
**Repository:** https://github.com/rashidquamar1/databricks-agentbricks-customer-support
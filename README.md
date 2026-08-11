# Customer Support Agent

An AI-powered customer support agent built with **LangGraph**, **LangChain**, and **OpenAI**.

This project demonstrates how to build an agentic customer support system capable of classifying tickets, retrieving knowledge using semantic search, generating responses, and using Human-in-the-Loop approval workflows.

---

# Features

## Ticket Classification

The agent analyzes customer messages and extracts:

- Category
- Intent
- Priority
- Sentiment
- Confidence score
- Classification rationale

The classification is performed using:

- OpenAI LLM
- Pydantic structured output

---

## Knowledge Retrieval (RAG)

The agent uses a Retrieval-Augmented Generation (RAG) architecture.

Current implementation:

- OpenAI Embeddings
- FAISS vector similarity search
- Semantic document retrieval
- Retrieval confidence scoring
- Threshold-based context validation

The workflow:

```
Customer Query

      |
      v

OpenAI Embedding

      |
      v

FAISS Vector Search

      |
      v

Relevant Knowledge Documents

      |
      v

Confidence Check
```

If the retrieved context is not reliable, the agent escalates instead of generating an unsupported answer.

---

## Human-in-the-Loop

The workflow includes human approval checkpoints.

Two review stages are implemented:

### 1. Classification Review

The reviewer can:

- Approve ticket classification
- Escalate the case


### 2. Final Response Review

The reviewer can:

- Approve the generated response
- Edit the response
- Escalate the case

---

## AI Response Generation

The agent generates customer responses using:

- Customer message
- Ticket classification
- Retrieved knowledge documents

The response generation uses:

- OpenAI models
- Structured output validation
- Safety rules for escalation

---

## Persistence

Conversation state is persisted using:

- LangGraph checkpoint system
- SQLite database

This allows:

- Workflow interruption
- Human approval pauses
- Workflow resume using thread ID

---

## Streamlit Interface

A web interface allows users to interact with the customer support agent.

The interface provides:

- Customer ID input
- Customer message input
- Ticket analysis display
- Human approval controls
- Retrieved documents visualization
- Generated responses

---

# Architecture

```
                    Customer
                       |
                       v

              Streamlit Interface

                       |
                       v

              LangGraph Workflow

                       |
        --------------------------------
        |                              |
        v                              v

 Ticket Classification          Human Approval

        |
        v

 Knowledge Retrieval

        |
        v

 OpenAI Embeddings

        |
        v

 FAISS Vector Search

        |
        v

 Retrieval Confidence Check

        |
        +----------------+
        |                |
        v                v

  Generate Response   Escalate Case

        |
        v

 Final Human Review

        |
        v

 Customer Response
```

---

# Project Structure

```
Customer_support_agent/

│
├── app/
│   ├── config.py              # OpenAI configuration
│   ├── state.py               # LangGraph state definition
│   ├── models.py              # Pydantic structured models
│   ├── knowledge_base.py      # Customer support knowledge base
│   ├── retrieval.py           # FAISS retrieval logic
│   ├── llm_service.py         # LLM classification and generation
│   ├── nodes.py               # LangGraph workflow nodes
│   ├── graph.py               # Workflow graph construction
│   └── persistence.py         # SQLite checkpoint configuration
│
├── tests/
│   ├── test_retrieval.py       # Retrieval tests
│   ├── test_nodes.py           # Node tests
│   └── test_routing.py         # Routing tests
│
├── create_embeddings.py        # Generate FAISS vector index
├── main.py                     # CLI execution
├── streamlit_app.py            # Web interface
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Workflow Example

Customer message:

```
I forgot my password
```

Workflow:

```
Customer Message

        |
        v

Ticket Classification


Category: account

Intent: password_reset

Priority: medium


        |
        v


Human Classification Review


        |
        v


Semantic Retrieval


OpenAI Embeddings

        |

FAISS Search


        |
        v


Retrieved Knowledge:


Password reset document


        |
        v


AI Draft Response


        |
        v


Human Final Review


        |
        v


Final Customer Response
```

---

# Installation

## 1. Clone Repository

```bash
git clone <repository-url>

cd Customer_support_agent
```

---

## 2. Create Virtual Environment

```bash
python3 -m venv .venv
```

Activate:

Mac/Linux:

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root:

```
OPENAI_API_KEY=your_api_key_here
```

---

# Create FAISS Index

Before running the application, generate embeddings:

```bash
python3 create_embeddings.py
```

This creates the FAISS vector index used for semantic retrieval.

---

# Run Application

## Streamlit Interface

Start the web application:

```bash
streamlit run streamlit_app.py
```

Open:

```
http://localhost:8501
```

---

## CLI Version

Run:

```bash
python3 main.py
```

---

# Run Tests

Execute:

```bash
pytest
```

Current tests:

```
7 tests passed
```

---

# Technologies Used

- Python
- LangChain
- LangGraph
- OpenAI API
- OpenAI Embeddings
- FAISS Vector Database
- Pydantic
- SQLite
- Streamlit
- Pytest

---

# Future Improvements

- Add reranking models for better document selection
- Implement hybrid search (keyword + vector search)
- Add external tools integration:
  - CRM systems
  - Order management
  - Customer databases
- Add multi-agent architecture
- Add monitoring and evaluation pipeline
- Deploy with Docker and cloud infrastructure

---

# Author

Customer Support Agent project built as an AI Agent engineering project using LangGraph, RAG, and modern LLM application architecture.
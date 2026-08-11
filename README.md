# Customer Support Agent

An AI-powered customer support agent built with **LangGraph**, **LangChain**, and **OpenAI**.

This project demonstrates how to build an agentic customer support system capable of classifying tickets, retrieving knowledge, generating responses, and using Human-in-the-Loop approval workflows.

---

## Features

### Ticket Classification

The agent analyzes customer messages and extracts:

- Category
- Intent
- Priority
- Sentiment
- Confidence score
- Classification rationale


### Knowledge Retrieval

The agent retrieves relevant information from a support knowledge base before generating a response.

Current implementation:
- Keyword-based retrieval system

Future improvement:
- Embeddings + Vector Database (FAISS)


### Human-in-the-Loop

The workflow includes human approval checkpoints:

1. Classification Review
2. Final Response Review

The human reviewer can:

- Approve the workflow
- Escalate the case


### AI Response Generation

The agent generates customer responses using:

- Customer message
- Ticket classification
- Retrieved knowledge


### Persistence

Conversation state is persisted using:

- LangGraph checkpoint system
- SQLite database

This allows the workflow to pause and resume using a thread ID.


### Streamlit Interface

A web interface allows users to interact with the support agent.

The interface provides:

- Customer input
- Ticket analysis
- Human approval buttons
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
   +--> Ticket Classification
   |
   +--> Human Approval
   |
   +--> Knowledge Retrieval
   |
   +--> AI Response Generation
   |
   +--> Final Human Review
   |
   v
Final Customer Response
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
│   ├── knowledge_base.py      # Support knowledge base
│   ├── retrieval.py           # Knowledge retrieval logic
│   ├── llm_service.py         # LLM interaction functions
│   ├── nodes.py               # LangGraph workflow nodes
│   ├── graph.py               # Graph construction
│   └── persistence.py         # SQLite checkpoint configuration
│
├── tests/
│   ├── test_retrieval.py       # Retrieval tests
│   ├── test_nodes.py           # Node tests
│   └── test_routing.py         # Routing tests
│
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
I cannot reset my password
```

Workflow:

```
Customer Message
        |
        v
Ticket Classification

Category: account
Intent: password_reset
Priority: high

        |
        v

Human Classification Review

        |
        v

Knowledge Retrieval

        |
        v

AI Draft Response

        |
        v

Human Final Review

        |
        v

Final Response
```

---

# Installation

## 1. Clone repository

```bash
git clone <repository-url>

cd Customer_support_agent
```

---

## 2. Create virtual environment

```bash
python3 -m venv .venv
```

Activate:

Mac/Linux:

```bash
source .venv/bin/activate
```

---

## 3. Install dependencies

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

Run the agent from terminal:

```bash
python3 main.py
```

---

# Run Tests

Execute all tests:

```bash
pytest
```

Current test coverage:

```
7 tests passed
```

---

# Technologies Used

- Python
- LangChain
- LangGraph
- OpenAI API
- Pydantic
- SQLite
- Streamlit
- Pytest


---

# Future Improvements

- Replace keyword retrieval with embeddings
- Add FAISS vector database
- Add authentication system
- Add multi-user conversation history
- Deploy to cloud
- Add multi-agent architecture
- Add monitoring and evaluation system

---

# Author

Customer Support Agent project built as an AI Agent engineering project using LangGraph.
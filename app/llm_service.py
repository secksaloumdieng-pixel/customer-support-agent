from app.config import llm
from app.models import TicketClassification, ResolutionDecision
from app.state import State


classifier = llm.with_structured_output(TicketClassification)


def classify_with_llm(customer_message: str) -> TicketClassification:
    prompt = f"""
You are a customer support ticket classifier.

Read the ticket and classify:
- category
- intent
- priority
- sentiment
- confidence
- rationale

Ticket:
{customer_message}
"""
    return classifier.invoke(prompt)


resolver = llm.with_structured_output(ResolutionDecision)


def resolve_with_llm(state: State) -> ResolutionDecision:
    kb_text = "\n\n".join(
        [
            f"[{doc['id']}] {doc['title']}\nCategory: {doc['category']}\n{doc['content']}"
            for doc in state.get("retrieved_docs", [])
        ]
    )

    prompt = f"""
You are a customer support resolution assistant.

Use the ticket classification, customer message, and retrieved knowledge
to draft a helpful and safe support response.

Rules:
- If the issue involves security risk, missing verification, locked account, legal risk,
  or insufficient information, set needs_escalation=true.
- Keep the response clear, polite, and actionable.
- Do not invent policy beyond the knowledge provided.

Customer ID: {state.get('customer_id', '')}
Message: {state.get('customer_message', '')}
Category: {state.get('classification_category', '')}
Intent: {state.get('classification_intent', '')}
Priority: {state.get('classification_priority', '')}
Sentiment: {state.get('classification_sentiment', '')}
Approval notes: {state.get('approval_notes', '')}

Retrieved Knowledge:
{kb_text if kb_text else "No relevant knowledge found."}
"""
    return resolver.invoke(prompt)
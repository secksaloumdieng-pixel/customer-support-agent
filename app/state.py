from typing import TypedDict, List, Dict, Any


class State(TypedDict, total=False):
    customer_id: str
    customer_message: str

    classification_category: str
    classification_intent: str
    classification_priority: str
    classification_sentiment: str
    classification_confidence: float
    classification_rationale: str

    initial_route: str

    approval_decision: str
    approval_notes: str

    retrieved_docs: List[Dict[str, Any]]

    draft_response: str
    final_response: str

    resolution_confidence: float

    needs_escalation: bool
    escalation_reason: str

    status: str
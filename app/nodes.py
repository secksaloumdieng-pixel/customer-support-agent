from app.state import State
from app.llm_service import (
    classify_with_llm,
    resolve_with_llm
)
from app.retrieval import simple_retrieve

from langgraph.types import interrupt



def classify_ticket(state: State) -> State:

    result = classify_with_llm(
        state["customer_message"]
    )

    initial_route = (
        "retrieve"
        if result.category in [
            "billing",
            "technical",
            "order",
            "account"
        ]
        else "escalate"
    )

    return {
        "classification_category": result.category,
        "classification_intent": result.intent,
        "classification_priority": result.priority,
        "classification_sentiment": result.sentiment,
        "classification_confidence": result.confidence,
        "classification_rationale": result.rationale,
        "initial_route": initial_route,
        "status": "classified",
    }



def approval_gate(state: State) -> State:

    if (
        state.get("classification_priority") in [
            "high",
            "urgent"
        ]
        or state.get("classification_confidence", 0) < 0.70
        or state.get("classification_category") in [
            "billing",
            "account"
        ]
    ):

        decision = interrupt(
            {
                "stage": "classification_review",
                "message": "Review ticket classification and approve routing.",
                "ticket": state["customer_message"],
                "classification": {
                    "category": state["classification_category"],
                    "intent": state["classification_intent"],
                    "priority": state["classification_priority"],
                    "sentiment": state["classification_sentiment"],
                    "confidence": state["classification_confidence"],
                    "rationale": state["classification_rationale"],
                    "proposed_route": state["initial_route"],
                },
                "expected_reply_format": {
                    "decision": "approved | escalate",
                    "notes": "optional reviewer notes"
                }
            }
        )

        return {
            "approval_decision": decision["decision"],
            "approval_notes": decision.get("notes", "")
        }


    return {
        "approval_decision": "approved",
        "approval_notes": "Auto approved"
    }



def route_after_approval(state: State):

    if state.get("approval_decision") == "escalate":
        return "escalate_case"

    if state.get("initial_route") == "retrieve":
        return "retrieve_knowledge"

    return "escalate_case"



def retrieve_knowledge(state: State) -> State:

    docs = simple_retrieve(
        query=state["customer_message"],
        category=state["classification_category"],
        top_k=3
    )

    return {
        "retrieved_docs": docs,
        "status": "knowledge_retrieved"
    }



def draft_resolution(state: State) -> State:

    result = resolve_with_llm(state)

    return {
        "draft_response": result.draft_response,
        "needs_escalation": result.needs_escalation,
        "escalation_reason": result.escalation_reason,
        "resolution_confidence": result.confidence,
        "status": "draft_ready"
    }



def final_review_gate(state: State) -> State:

    decision = interrupt(
        {
            "stage": "final_response_review",
            "message": "Approve, edit, or escalate the drafted response.",
            "draft_response": state["draft_response"],
            "needs_escalation": state["needs_escalation"],
            "escalation_reason": state["escalation_reason"],
            "confidence": state["resolution_confidence"],
            "expected_reply_format": {
                "decision": "approve | edit | escalate",
                "edited_response": "required only if decision=edit",
                "notes": "optional reviewer notes"
            }
        }
    )

    if decision["decision"] == "edit":

        return {
            "final_response": decision["edited_response"],
            "approval_notes": decision.get("notes", "")
        }


    return {
        "approval_decision": decision["decision"],
        "approval_notes": decision.get("notes", "")
    }



def route_resolution_or_escalation(state: State):

    if state.get("approval_decision") == "escalate":
        return "escalate_case"

    if state.get("needs_escalation"):
        return "escalate_case"

    return "resolve_case"



def resolve_case(state: State) -> State:

    return {
        "final_response": state["draft_response"],
        "status": "resolved"
    }



def escalate_case(state: State) -> State:

    reason = state.get("escalation_reason")

    if not reason:
        reason = "Human reviewer requested escalation"

    return {
        "final_response": (
            "Your case has been escalated to a human support specialist. "
            f"Reason: {reason}."
        ),
        "status": "escalated"
    }
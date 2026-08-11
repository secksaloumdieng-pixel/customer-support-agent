from app.state import State

from app.llm_service import (
    classify_with_llm,
    resolve_with_llm
)

from app.retrieval import simple_retrieve

from langgraph.types import interrupt



# ==========================
# CLASSIFY TICKET
# ==========================

def classify_ticket(state: State):

    result = classify_with_llm(
        state["customer_message"]
    )

    state["classification_category"] = result.category
    state["classification_intent"] = result.intent
    state["classification_priority"] = result.priority
    state["classification_sentiment"] = result.sentiment
    state["classification_confidence"] = result.confidence
    state["classification_rationale"] = result.rationale

    state["initial_route"] = "retrieve"

    state["status"] = "classified"

    return state



# ==========================
# CLASSIFICATION HUMAN REVIEW
# ==========================

def approval_gate(state: State):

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
                "proposed_route": state["initial_route"]
            },
            "expected_reply_format": {
                "decision": "approved | escalate",
                "notes": "optional reviewer notes"
            }
        }
    )

    state["approval_decision"] = decision["decision"]

    state["approval_notes"] = decision.get(
        "notes",
        ""
    )

    return state



# ==========================
# ROUTE AFTER APPROVAL
# ==========================

def route_after_approval(state: State):

    if state.get("approval_decision") == "escalate":
        return "escalate_case"

    return "retrieve_knowledge"



# ==========================
# RETRIEVE KNOWLEDGE
# ==========================

def retrieve_knowledge(state: State):

    docs = simple_retrieve(
        query=state["customer_message"],
        category=state.get(
            "classification_category",
            "general"
        ),
        top_k=3
    )


    if not docs:

        state["retrieved_docs"] = []

        state["needs_escalation"] = True

        state["escalation_reason"] = (
            "Low retrieval confidence"
        )

        state["status"] = "escalated"

        return state



    state["retrieved_docs"] = docs

    state["status"] = "knowledge_retrieved"

    return state



# ==========================
# DRAFT RESPONSE
# ==========================

def draft_resolution(state: State):

    result = resolve_with_llm(
        state
    )


    state["draft_response"] = result.draft_response

    state["resolution_confidence"] = result.confidence

    state["needs_escalation"] = result.needs_escalation

    state["escalation_reason"] = result.escalation_reason

    state["status"] = "draft_ready"


    return state



# ==========================
# ROUTE AFTER RESOLUTION
# ==========================

def route_resolution_or_escalation(state: State):

    if state.get("needs_escalation"):

        return "escalate_case"


    return "resolve_case"



# ==========================
# RESOLVE CASE
# ==========================

def resolve_case(state: State):

    state["final_response"] = state.get(
        "draft_response",
        ""
    )

    state["status"] = "resolved"

    return state



# ==========================
# ESCALATE CASE
# ==========================

def escalate_case(state: State):

    state["final_response"] = (
        "Your case has been escalated to a "
        "human support specialist. "
        f"Reason: {state.get('escalation_reason', '')}"
    )

    state["status"] = "escalated"

    return state



# ==========================
# FINAL REVIEW
# ==========================

def final_review_gate(state: State):

    decision = interrupt(
        {
            "stage": "final_response_review",
            "message": "Approve, edit, or escalate the drafted response.",
            "draft_response": state.get(
                "draft_response",
                ""
            ),
            "needs_escalation": state.get(
                "needs_escalation",
                False
            ),
            "escalation_reason": state.get(
                "escalation_reason",
                ""
            ),
            "confidence": state.get(
                "resolution_confidence",
                0
            ),
            "expected_reply_format": {
                "decision": "approve | edit | escalate",
                "edited_response": "required only if decision=edit",
                "notes": "optional reviewer notes"
            }
        }
    )


    if decision["decision"] == "approve":

        state["final_response"] = state.get(
            "draft_response",
            ""
        )

        state["status"] = "resolved"



    elif decision["decision"] == "edit":

        state["final_response"] = decision.get(
            "edited_response",
            state.get("draft_response", "")
        )

        state["status"] = "resolved"



    elif decision["decision"] == "escalate":

        return escalate_case(state)


    return state
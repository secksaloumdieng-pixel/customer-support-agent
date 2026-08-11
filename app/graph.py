from langgraph.graph import StateGraph, START, END

from app.state import State
from app.nodes import (
    classify_ticket,
    approval_gate,
    route_after_approval,
    retrieve_knowledge,
    draft_resolution,
    final_review_gate,
    route_resolution_or_escalation,
    resolve_case,
    escalate_case,
)


builder = StateGraph(State)

builder.add_node("classify_ticket", classify_ticket)
builder.add_node("approval_gate", approval_gate)
builder.add_node("retrieve_knowledge", retrieve_knowledge)
builder.add_node("draft_resolution", draft_resolution)
builder.add_node("final_review_gate", final_review_gate)
builder.add_node("resolve_case", resolve_case)
builder.add_node("escalate_case", escalate_case)

builder.add_edge(START, "classify_ticket")
builder.add_edge("classify_ticket", "approval_gate")

builder.add_conditional_edges(
    "approval_gate",
    route_after_approval,
    {
        "retrieve_knowledge": "retrieve_knowledge",
        "escalate_case": "escalate_case",
    },
)

builder.add_edge("retrieve_knowledge", "draft_resolution")
builder.add_edge("draft_resolution", "final_review_gate")

builder.add_conditional_edges(
    "final_review_gate",
    route_resolution_or_escalation,
    {
        "resolve_case": "resolve_case",
        "escalate_case": "escalate_case",
    },
)

builder.add_edge("resolve_case", END)
builder.add_edge("escalate_case", END)


# Compile the LangGraph workflow with persistence enabled.
from app.persistence import checkpointer

graph = builder.compile(
    checkpointer=checkpointer
)
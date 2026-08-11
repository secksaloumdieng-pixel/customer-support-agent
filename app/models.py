from typing import Literal

from pydantic import BaseModel, Field


class TicketClassification(BaseModel):
    category: Literal["billing", "technical", "order", "account", "general"]
    intent: Literal[
        "refund_request",
        "payment_issue",
        "bug_report",
        "password_reset",
        "order_status",
        "account_access",
        "complaint",
        "general_question",
        "other"
    ]
    priority: Literal["low", "medium", "high", "urgent"]
    sentiment: Literal["positive", "neutral", "negative"]
    confidence: float = Field(ge=0, le=1)
    rationale: str


class ResolutionDecision(BaseModel):
    draft_response: str
    needs_escalation: bool
    escalation_reason: str
    confidence: float = Field(ge=0, le=1)
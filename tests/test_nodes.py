from app.nodes import (
    resolve_case,
    escalate_case
)


def test_resolve_case():

    state = {
        "draft_response": "Your issue is solved."
    }

    result = resolve_case(state)

    assert result["status"] == "resolved"
    assert result["final_response"] == "Your issue is solved."



def test_escalate_case():

    state = {
        "escalation_reason": "Security issue"
    }

    result = escalate_case(state)

    assert result["status"] == "escalated"
    assert "Security issue" in result["final_response"]
from app.nodes import (
    route_after_approval,
    route_resolution_or_escalation
)


def test_route_after_approval_retrieve():

    state = {
        "approval_decision": "approved",
        "initial_route": "retrieve"
    }

    result = route_after_approval(state)

    assert result == "retrieve_knowledge"



def test_route_after_approval_escalate():

    state = {
        "approval_decision": "escalate"
    }

    result = route_after_approval(state)

    assert result == "escalate_case"



def test_route_resolution_success():

    state = {
        "needs_escalation": False
    }

    result = route_resolution_or_escalation(state)

    assert result == "resolve_case"



def test_route_resolution_escalation():

    state = {
        "needs_escalation": True
    }

    result = route_resolution_or_escalation(state)

    assert result == "escalate_case"
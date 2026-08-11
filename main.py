from app.graph import graph
from langgraph.types import Command


def run_agent():

    config = {
        "configurable": {
            "thread_id": "customer_12345"
        }
    }

    initial_state = {
        "customer_id": "12345",
        "customer_message": "I cannot reset my password."
    }

    result = graph.invoke(
        initial_state,
        config=config
    )

    approval_result = graph.invoke(
        Command(
            resume={
                "decision": "approved",
                "notes": "Reviewed and approved by support agent."
            }
        ),
        config=config
    )

    final_result = graph.invoke(
        Command(
            resume={
                "decision": "approve",
                "notes": "Final response approved."
            }
        ),
        config=config
    )

    return final_result


if __name__ == "__main__":

    response = run_agent()

    print("\n=== Customer Support Response ===")
    print(response["final_response"])

    print("\n=== Status ===")
    print(response["status"])
import streamlit as st

from app.graph import graph
from langgraph.types import Command


st.title("Customer Support Agent")


# Session state
if "config" not in st.session_state:
    st.session_state.config = None

if "result" not in st.session_state:
    st.session_state.result = None


customer_id = st.text_input(
    "Customer ID",
    value="12345"
)

customer_message = st.text_area(
    "Customer message"
)


def run_agent():

    config = {
        "configurable": {
            "thread_id": customer_id
        }
    }

    st.session_state.config = config

    initial_state = {
        "customer_id": customer_id,
        "customer_message": customer_message
    }

    return graph.invoke(
        initial_state,
        config=config
    )


def resume_agent(decision, notes=""):

    return graph.invoke(
        Command(
            resume={
                "decision": decision,
                "notes": notes
            }
        ),
        config=st.session_state.config
    )


# Start workflow
if st.button("Submit"):

    st.session_state.result = run_agent()



# Display result
if st.session_state.result:

    result = st.session_state.result


    # Ticket Analysis
    st.subheader("Ticket Analysis")


    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Category",
            result.get("classification_category", "")
        )

    with col2:
        st.metric(
            "Priority",
            result.get("classification_priority", "")
        )

    with col3:
        st.metric(
            "Confidence",
            result.get("classification_confidence", "")
        )


    st.write(
        f"**Intent:** {result.get('classification_intent', '')}"
    )

    st.write(
        f"**Sentiment:** {result.get('classification_sentiment', '')}"
    )



    # Human-in-the-loop
    if "__interrupt__" in result:

        interrupt_data = result["__interrupt__"][0].value


        st.warning(
            interrupt_data["message"]
        )


        # First review
        if interrupt_data["stage"] == "classification_review":

            st.subheader("Classification Review")


            classification = interrupt_data["classification"]


            st.write(
                f"""
                Category: {classification["category"]}

                Intent: {classification["intent"]}

                Priority: {classification["priority"]}

                Confidence: {classification["confidence"]}
                """
            )


            col1, col2 = st.columns(2)


            with col1:

                if st.button("Approve Classification ✅"):

                    response = resume_agent(
                        "approved",
                        "Classification approved from Streamlit"
                    )

                    st.session_state.result = response
                    st.rerun()


            with col2:

                if st.button("Escalate Case 🚨"):

                    response = resume_agent(
                        "escalate",
                        "Escalated from Streamlit"
                    )

                    st.session_state.result = response
                    st.rerun()



        # Final response review
        elif interrupt_data["stage"] == "final_response_review":

            st.subheader("Draft Response")


            st.text_area(
                "Generated answer",
                interrupt_data["draft_response"],
                height=250
            )


            col1, col2 = st.columns(2)


            with col1:

                if st.button("Approve Response ✅"):

                    response = resume_agent(
                        "approve",
                        "Final response approved from Streamlit"
                    )

                    st.session_state.result = response
                    st.rerun()


            with col2:

                if st.button("Escalate Response 🚨"):

                    response = resume_agent(
                        "escalate",
                        "Final response escalated from Streamlit"
                    )

                    st.session_state.result = response
                    st.rerun()



    else:

        st.success(
            f"Workflow completed - Status: {result.get('status')}"
        )


        st.subheader("Final Response")


        st.text_area(
            "Customer answer",
            result.get("final_response", ""),
            height=250
        )
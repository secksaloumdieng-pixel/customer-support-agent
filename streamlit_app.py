import streamlit as st

from app.graph import graph
from langgraph.types import Command


st.title("Customer Support Agent")


customer_id = st.text_input(
    "Customer ID",
    value="12345"
)

customer_message = st.text_area(
    "Customer message"
)


if "config" not in st.session_state:
    st.session_state.config = None


if "result" not in st.session_state:
    st.session_state.result = None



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



# ==========================
# START WORKFLOW
# ==========================

if st.button("Submit"):

    result = run_agent()

    st.session_state.result = result



# ==========================
# DISPLAY RESULT
# ==========================

if st.session_state.result:

    result = st.session_state.result


    # Ticket analysis

    st.subheader("Ticket Analysis")

    st.write(
        {
            "Category": result.get("classification_category"),
            "Intent": result.get("classification_intent"),
            "Priority": result.get("classification_priority"),
            "Sentiment": result.get("classification_sentiment"),
            "Confidence": result.get("classification_confidence"),
        }
    )


    # ==========================
    # HUMAN REVIEW
    # ==========================

    if "__interrupt__" in result:

        interrupt_data = result["__interrupt__"][0].value


        st.warning(
            interrupt_data["message"]
        )


        # Classification review

        if interrupt_data["stage"] == "classification_review":


            st.subheader("Classification Review")


            st.write(
                interrupt_data["classification"]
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


            st.subheader("Generated Response")


            st.write(
                interrupt_data["draft_response"]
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


        # ==========================
        # COMPLETED WORKFLOW
        # ==========================

        st.success(
            f"Workflow completed - Status: {result.get('status')}"
        )


        # ==========================
        # RETRIEVED DOCUMENTS
        # ==========================

        if "retrieved_docs" in result:


            st.subheader(
                "Retrieved Documents"
            )


            for doc in result["retrieved_docs"]:


                st.write(
                    {
                        "Title": doc["title"],
                        "Category": doc["category"],
                        "Score": round(doc.get("score", 0), 4),
                        "Content": doc["content"]
                    }
                )


                st.divider()



        # ==========================
        # FINAL RESPONSE
        # ==========================

        st.subheader(
            "Final Response"
        )


        st.text_area(
            "Customer answer",
            value=result.get("final_response", ""),
            height=300
        )
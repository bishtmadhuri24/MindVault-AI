
import streamlit as st
import uuid

from graph.workflow import build_graph
from memory.memory_viewer import (
    get_all_memories,
    delete_memory,
    update_memory
)


# Page configuration
st.set_page_config(
    page_title="MindVault AI",
    page_icon="🧠",
    layout="wide"
)


# Initialize graph
@st.cache_resource
def get_ai_graph():
    return build_graph()


graph = get_ai_graph()


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "user_id" not in st.session_state:
    st.session_state.user_id = "user_001"

if "show_memories" not in st.session_state:
    st.session_state.show_memories = False


# Sidebar
st.sidebar.title("🧠 MindVault AI")
st.sidebar.write("Intelligent Personal Knowledge Assistant")

st.sidebar.divider()

st.sidebar.subheader("Memory Architecture")
st.sidebar.success("Short-Term Memory: Active")
st.sidebar.success("Long-Term Memory: Active")
st.sidebar.success("Semantic Search: Active")


# Clear Chat
if st.sidebar.button("Clear Chat", use_container_width=True):
    st.session_state.messages = []
    st.session_state.thread_id = str(uuid.uuid4())
    st.rerun()


# Memory Dashboard
st.sidebar.divider()
st.sidebar.subheader("🧠 Memory Dashboard")

if st.sidebar.button("View Saved Memories", use_container_width=True):
    st.session_state.show_memories = True


if st.session_state.show_memories:

    memories = get_all_memories(st.session_state.user_id)

    if memories:

        st.sidebar.caption(f"Total Memories: {len(memories)}")

        for memory in memories:

            with st.sidebar.expander(memory["key"]):

                # Current memory
                st.write(f"Category: {memory['category']}")
                st.write(f"Memory: {memory['value']}")

                # Edit memory
                with st.form(key=f"edit_{memory['key']}"):

                    new_category = st.text_input(
                        "Category",
                        value=memory["category"]
                    )

                    new_value = st.text_area(
                        "Memory Value",
                        value=memory["value"]
                    )

                    submitted = st.form_submit_button("Update Memory")

                    if submitted:

                        if not new_category.strip() or not new_value.strip():
                            st.error("Category and memory value cannot be empty.")

                        else:
                            update_memory(
                                st.session_state.user_id,
                                memory["key"],
                                new_category.strip(),
                                new_value.strip()
                            )

                            st.success("Memory updated successfully!")
                            st.rerun()

                # Delete memory
                if st.button(
                    "Delete Memory",
                    key=f"delete_{memory['key']}"
                ):

                    delete_memory(
                        st.session_state.user_id,
                        memory["key"]
                    )

                    st.success("Memory deleted!")
                    st.rerun()

    else:
        st.sidebar.info("No memories found.")


# Main interface
st.title("🧠 MindVault AI")
st.caption("Your personal AI assistant with intelligent memory")
st.divider()


# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
user_query = st.chat_input("Ask MindVault anything...")


if user_query:

    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    with st.chat_message("user"):
        st.markdown(user_query)

    # Run LangGraph
    with st.chat_message("assistant"):

        with st.spinner("MindVault is thinking..."):

            config = {
                "configurable": {
                    "thread_id": st.session_state.thread_id
                }
            }

            result = graph.invoke(
                {
                    "user_query": user_query,
                    "user_id": st.session_state.user_id,
                    "messages": []
                },
                config=config
            )

            ai_response = result["ai_response"]
            st.markdown(ai_response)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response
    })

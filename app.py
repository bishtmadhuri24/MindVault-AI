from graph.workflow import build_graph
from database.store import get_store

graph = build_graph()

user_id = "user_001"

# Initialize long-term memory
store = get_store()

namespace = (user_id, "memories")

store.put(
    namespace,
    "current_project",
    {
        "project": "MindVault AI",
        "technologies": [
            "Python",
            "LangGraph",
            "Gemini",
            "ChromaDB"
        ]
    }
)

print("Long-term memory initialized!")

def ask_question(question, thread_id):

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    initial_state = {
        "user_query": question,
        "query_type": "",
        "user_id": user_id,
        "retrieved_memories": [],
        "ai_response": "",
        "messages": []
    }

    result = graph.invoke(initial_state, config=config)

    print(f"\nThread: {thread_id}")
    print("User:", question)
    print("AI:", result["ai_response"])


# Conversation A
ask_question(
    "My current project is MindVault AI.",
    "thread_A"
)

ask_question(
    "What is my current project?",
    "thread_A"
)


# Conversation B
ask_question(
    "My current project is Customer Support AI.",
    "thread_B"
)

ask_question(
    "What is my current project?",
    "thread_B"
)
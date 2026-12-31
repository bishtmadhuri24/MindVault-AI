
from services.llm_service import get_llm
from memory.memory_retriever import search_memories
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.runtime import Runtime

from memory.memory_extractor import extract_memories
from memory.memory_manager import save_extracted_memories


# 1. Technical AI Response
def technical_response(state):

    llm = get_llm()

    query = state["user_query"]
    memories = state.get("retrieved_memories", [])
    long_term_memories = state.get("long_term_memories", [])
    history = state.get("messages", [])[-6:]

    conversation_history = "\n".join(
        [
            f"{message.type}: {message.content}"
            for message in history
        ]
    )

    memory_context = "\n".join(
        [f"- {memory}" for memory in memories]
    )

    long_term_context = "\n".join(
        [f"- {memory}" for memory in long_term_memories]
    )

    prompt = f"""
    You are a technical AI assistant.

    Previous Conversation:
    {conversation_history}

    Semantic Memories from ChromaDB:
    {memory_context}

    Long-Term User Memories from LangGraph Store:
    {long_term_context}

    Current User Question:
    {query}

    Instructions:
    - Answer clearly with technical examples.
    - Use previous conversation when relevant.
    - Use retrieved long-term memories when relevant.
    - Do not invent personal facts.
    """

    response = llm.invoke(prompt)
    answer = response.text

    return {
        "ai_response": answer,
        "messages": [
            HumanMessage(content=query),
            AIMessage(content=answer)
        ]
    }


# 2. General AI Response
def general_response(state):

    llm = get_llm()

    query = state["user_query"]
    memories = state.get("retrieved_memories", [])
    long_term_memories = state.get("long_term_memories", [])
    history = state.get("messages", [])[-6:]

    conversation_history = "\n".join(
        [
            f"{message.type}: {message.content}"
            for message in history
        ]
    )

    memory_context = "\n".join(
        [f"- {memory}" for memory in memories]
    )

    long_term_context = "\n".join(
        [f"- {memory}" for memory in long_term_memories]
    )

    prompt = f"""
    You are a friendly personal AI assistant.

    Previous Conversation:
    {conversation_history}

    Semantic Memories from ChromaDB:
    {memory_context}

    Long-Term User Memories from LangGraph Store:
    {long_term_context}

    Current User Question:
    {query}

    Instructions:
    - Answer conversationally.
    - Use previous conversation when relevant.
    - Use retrieved long-term memories when relevant.
    - Do not invent personal facts.
    """

    response = llm.invoke(prompt)
    answer = response.text

    return {
        "ai_response": answer,
        "messages": [
            HumanMessage(content=query),
            AIMessage(content=answer)
        ]
    }


# 3. Query Classification
def analyze_query(state):

    query = state["user_query"]

    llm = get_llm()

    prompt = f"""
    Classify the following query into one category:

    - technical
    - general

    Query: {query}

    Return only the category name.
    """

    response = llm.invoke(prompt)

    query_type = response.text.strip().lower()

    if query_type not in ["technical", "general"]:
        query_type = "general"

    print("Detected Query Type:", query_type)

    return {
        "query_type": query_type
    }


# 4. Retrieve Semantic Memories from ChromaDB
def retrieve_memories(state):

    query = state["user_query"]
    user_id = state["user_id"]

    memories = search_memories(
        query=query,
        user_id=user_id,
        limit=3
    )

    print("\nRetrieved Memories:")

    for memory in memories:
        print("-", memory)

    return {
        "retrieved_memories": memories
    }


# 5. Retrieve Long-Term Memories from LangGraph Store
def retrieve_long_term_memory(state, runtime: Runtime):

    user_id = state["user_id"]

    namespace = (user_id, "memories")

    memories = runtime.store.search(namespace)

    retrieved_data = [
        item.value for item in memories
    ]

    print("\nLong-Term Store Memories:")
    print(retrieved_data)

    return {
        "long_term_memories": retrieved_data
    }


# 6. Automatically Extract and Save Memories
def extract_and_save_memories(state):

    user_id = state["user_id"]
    user_message = state["user_query"]

    memories = extract_memories(user_message)

    print("\nExtracted User Memories:")
    print(memories)

    if memories:
        save_extracted_memories(user_id, memories)
    else:
        print("No important memories found.")

    return {
        "extracted_memories": memories
    }

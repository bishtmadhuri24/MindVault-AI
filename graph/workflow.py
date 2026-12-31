
from langgraph.graph import StateGraph, START, END

from database.checkpointer import get_checkpointer
from database.store import get_store

from graph.state import MindVaultState

from graph.nodes import (
    analyze_query,
    technical_response,
    general_response,
    retrieve_memories,
    retrieve_long_term_memory,
    extract_and_save_memories
)

from graph.routing import route_query


def build_graph():

    builder = StateGraph(MindVaultState)

    # Register nodes
    builder.add_node("analyze_query", analyze_query)
    builder.add_node(
        "extract_and_save_memories",
        extract_and_save_memories
    )
    builder.add_node(
        "retrieve_long_term_memory",
        retrieve_long_term_memory
    )
    builder.add_node("retrieve_memories", retrieve_memories)
    builder.add_node("technical_response", technical_response)
    builder.add_node("general_response", general_response)

    # Workflow starts here
    builder.add_edge(START, "analyze_query")

    # Extract and save user memories
    builder.add_edge(
        "analyze_query",
        "extract_and_save_memories"
    )

    # Retrieve long-term memories
    builder.add_edge(
        "extract_and_save_memories",
        "retrieve_long_term_memory"
    )

    # Retrieve semantic memories from ChromaDB
    builder.add_edge(
        "retrieve_long_term_memory",
        "retrieve_memories"
    )

    # Route to the appropriate response node
    builder.add_conditional_edges(
        "retrieve_memories",
        route_query,
        {
            "technical": "technical_response",
            "general": "general_response"
        }
    )

    # End workflow
    builder.add_edge("technical_response", END)
    builder.add_edge("general_response", END)

    # Configure Checkpointer and Store
    checkpointer = get_checkpointer()
    store = get_store()

    return builder.compile(
        checkpointer=checkpointer,
        store=store
    )

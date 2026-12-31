from typing import Annotated, TypedDict

from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages


class MindVaultState(TypedDict):
    user_query: str
    query_type: str
    user_id: str
    retrieved_memories: list[str]
    ai_response: str
    long_term_memories: list[dict]
    extracted_memories: list[dict]

    # Short-term conversational memory
    messages: Annotated[list[AnyMessage], add_messages]
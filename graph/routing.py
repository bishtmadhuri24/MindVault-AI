def route_query(state):

    query_type = state["query_type"]

    if query_type == "technical":
        return "technical"

    return "general"
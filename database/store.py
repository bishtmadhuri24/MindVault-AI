from langgraph.store.memory import InMemoryStore

# Shared Store instance
_store = InMemoryStore()


def get_store():
    return _store
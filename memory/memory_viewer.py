
from database.store import get_store


def get_all_memories(user_id):

    store = get_store()
    namespace = (user_id, "memories")

    memories = store.search(namespace)

    result = []

    for item in memories:
        result.append({
            "key": item.key,
            "category": item.value.get("category"),
            "value": item.value.get("value")
        })

    return result


def delete_memory(user_id, memory_key):

    store = get_store()
    namespace = (user_id, "memories")

    store.delete(namespace, memory_key)

    return True

def update_memory(user_id, memory_key, category, value):
    store = get_store()
    namespace = (user_id, "memories")

    store.put(
        namespace,
        memory_key,
        {
            "category": category,
            "value": value
        }
    )
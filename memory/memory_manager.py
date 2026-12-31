
from database.store import get_store


def save_extracted_memories(user_id, memories):

    store = get_store()

    saved_count = 0

    for memory in memories:

        category = memory["category"]
        key = memory["key"]
        value = memory["value"]

        namespace = (user_id, "memories")
        # Save structured memory
        store.put(
            namespace,
            key,
            {
                "category": category,
                "value": value
            }
        )

        saved_count += 1

        print(f"Saved memory: {key}")

    print(f"\nTotal memories saved: {saved_count}")

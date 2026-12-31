
import json
import re

from services.llm_service import get_llm


def extract_memories(user_message: str):

    llm = get_llm()

    prompt = f"""
    You are a personal memory extraction assistant.

    Extract important long-term facts from the user's message.

    Extract facts such as:
    - Career and professional experience
    - Skills and technologies
    - Career goals
    - Current projects
    - Important long-term preferences

    Do not extract:
    - Greetings
    - Casual conversation
    - Temporary questions
    - General knowledge questions

    Return ONLY valid JSON in this format:

    {{
        "memories": [
            {{
                "category": "career",
                "key": "career_goal",
                "value": "Wants to become an AI Engineer"
            }}
        ]
    }}

    If there are no important facts, return:

    {{
        "memories": []
    }}

    User Message:
    {user_message}
    """

    response = llm.invoke(prompt)

    content = response.content

    # Handle list-based response content
    if isinstance(content, list):
        content = "".join(
            item.get("text", "")
            for item in content
            if isinstance(item, dict)
        )

    try:
        content = content.strip()

        # Remove Markdown code fences
        content = re.sub(
            r"^```(?:json)?\s*", "", content
        )
        content = re.sub(r"\s*```$", "", content)

        # Extract JSON object
        start = content.find("{")
        end = content.rfind("}")

        if start == -1 or end == -1:
            raise ValueError("No JSON object found")

        content = content[start:end + 1]

        data = json.loads(content)

        return data.get("memories", [])

    except (json.JSONDecodeError, ValueError) as error:

        print("Memory extraction failed:", error)
        print("Gemini raw response:", repr(content))

        return []

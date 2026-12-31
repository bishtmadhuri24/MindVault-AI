from langchain_google_genai import ChatGoogleGenerativeAI   #connects our application to Gemini

from config import MODEL_NAME

#keeps model initialization reusable and centralized.

def get_llm():

    llm = ChatGoogleGenerativeAI(
        model=MODEL_NAME
    )

    return llm
# MindVault AI

MindVault AI is a prototype personal knowledge assistant built with Streamlit, LangGraph, Gemini, and ChromaDB. It classifies questions, retrieves relevant memories, and can extract and save memories from conversations.

## Setup

1. Install the dependencies:

   ```powershell
   pip install -r requirements.text
   ```

2. Create a `.env` file in the project root and add your Google AI API key:

   ```text
   GOOGLE_API_KEY=your_api_key
   ```

3. Start the Streamlit app:

   ```powershell
   streamlit run streamlit_app.py
   ```

The `.env` file and local ChromaDB data are excluded from Git.

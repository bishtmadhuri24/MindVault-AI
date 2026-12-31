import chromadb

from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "chroma_db"


def get_chroma_client():

    client = chromadb.PersistentClient(
        path=str(DB_PATH)
    )

    return client
# src/retrieve.py
# Minimal retriever stub used for testing.
# Returns an empty list (no docs found) so the system exercises the fallback.

from typing import List, Dict

def retrieve_top_k(query: str, k: int = 5) -> List[Dict]:
    """
    Stub retriever: in real system this returns a list of chunks like:
    [{"doc_id": "doc1#sec", "text": "the doc text..."}, ...]
    For now return empty to force NO_ANSWER_FROM_CONTEXT behavior.
    """
    return []

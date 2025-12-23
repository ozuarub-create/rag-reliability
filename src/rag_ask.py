# src/rag_ask.py

from pathlib import Path
from src.retrieve import retrieve_top_k

# Load prompt and fallback
PROMPT = Path("prompts/base_prompt.txt").read_text()
FALLBACK = Path("prompts/fallback.txt").read_text()

# Guardrail limits
MAX_QUESTION_LENGTH = 500


def ask_with_context(question: str, top_k: int = 5) -> dict:
    """
    Main RAG entry point.
    Returns a dict with model_output and retrieved chunks.
    """

    # Guardrail 1: empty input
    if not question or not question.strip():
        return {
            "model_output": "ERROR: empty question",
            "retrieved": []
        }

    # Guardrail 2: too long input
    if len(question) > MAX_QUESTION_LENGTH:
        return {
            "model_output": "ERROR: question too long",
            "retrieved": []
        }

    # Retrieval
    retrieved = retrieve_top_k(question, k=top_k)

    # Guardrail 3: no context found → refuse
    if not retrieved:
        return {
            "model_output": FALLBACK,
            "retrieved": []
        }

    # Placeholder for model call (added later)
    return {
        "model_output": "NO_ANSWER_FROM_CONTEXT",
        "retrieved": retrieved
    }

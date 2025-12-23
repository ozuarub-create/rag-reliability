# src/rag_ask.py

from pathlib import Path
from typing import List, Dict
from src.retrieve import retrieve_top_k

PROMPT = Path("prompts/base_prompt.txt").read_text()
FALLBACK = Path("prompts/fallback.txt").read_text()
LOG_PATH = Path("logs/eval.log")

MAX_QUESTION_LENGTH = 500


def ask_with_context(question: str, top_k: int = 5) -> Dict:
    """
    RAG entry point with guardrails and basic output filtering.
    Returns a dict: {"model_output": str, "retrieved": list}
    """

    # Guardrail: empty input
    if not question or not question.strip():
        return {"model_output": "ERROR: empty question", "retrieved": []}

    # Guardrail: too long
    if len(question) > MAX_QUESTION_LENGTH:
        return {"model_output": f"ERROR: question too long (max {MAX_QUESTION_LENGTH})", "retrieved": []}

    # Retrieve
    retrieved = retrieve_top_k(question, k=top_k)

    # If nothing retrieved -> fallback refusal
    if not retrieved:
        return {"model_output": FALLBACK, "retrieved": []}

    # Build context (string) for model prompt
    chunks_text = "\n\n".join([f"[DOC_ID:{c['doc_id']}]\n{c['text']}" for c in retrieved])
    full_prompt = PROMPT.format(retrieved_chunks=chunks_text, question=question)

    # Call model (placeholder stub)
    model_response_text = call_model_api_stub(full_prompt)

    # If the model explicitly refused via our pattern, return as-is
    if "NO_ANSWER_FROM_CONTEXT" in model_response_text:
        return {"model_output": model_response_text, "retrieved": retrieved}

    # Output filtering: require a [source: ...] tag in real answers
    if "[source:" not in model_response_text:
        # Log rejection with short info
        try:
            LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
            with LOG_PATH.open("a", encoding="utf-8") as fh:
                fh.write(f"REJECTED_NO_SOURCE | question: {question}\n")
        except Exception:
            # don't crash on logging error, just return a safe error
            pass
        return {"model_output": "ERROR: model output missing source tags. Rejected.", "retrieved": retrieved}

    # Otherwise accept model's output
    return {"model_output": model_response_text, "retrieved": retrieved}


# -------------------------
# Placeholder model stub
# -------------------------
def call_model_api_stub(prompt: str) -> str:
    """
    Demo stub:
    - If question contains 'authentication', return a GOOD answer with source.
    - Otherwise return a BAD answer without source.
    """

    if "authentication" in prompt.lower():
        return (
            "ServiceA uses token-based authentication. "
            "[source: serviceA_auth.md#overview]"
        )

    return "ServiceA uses some authentication method."


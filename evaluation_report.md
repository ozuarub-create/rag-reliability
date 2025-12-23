# Week 6 – RAG Evaluation & Reliability Report

## Evaluation Dataset
A small evaluation dataset was created with questions mapped to expected source documents.
The dataset focuses on factual, documentation-based queries.

## Evaluation Process
Each question is processed through the RAG pipeline.
Answers are accepted only if:
- Relevant context is retrieved
- The answer contains an explicit source reference

If no context is retrieved, the system returns `NO_ANSWER_FROM_CONTEXT`.

## Results Summary
- The system correctly refuses to answer when no supporting documents are found.
- Answers without source citations are rejected and logged.
- No hallucinated or unsupported answers are returned.

## Failure Cases Identified
- Missing retrieval leads to safe refusal.
- Model outputs without sources are blocked.

## Reliability Improvements Implemented
- Strict context-only prompt
- Explicit refusal behavior
- Input validation guardrails
- Output filtering with logging

## Conclusion
The RAG system now prioritizes reliability and traceability.
All answers are grounded in retrieved sources or safely refused.

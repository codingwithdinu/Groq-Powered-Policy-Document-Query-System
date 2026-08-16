import os
from typing import Optional

from groq import Groq

from app.config import GROQ_API_KEY, GROQ_MODEL, PROMPTS_DIR


def _load_prompt(name: str) -> str:
    path = os.path.join(PROMPTS_DIR, name)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


PARSE_PROMPT = _load_prompt("parse_query.txt")
DECISION_PROMPT = _load_prompt("generate_decision.txt")


def _client() -> Groq:
    if not GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is not set. Add it to backend/.env")
    return Groq(api_key=GROQ_API_KEY)


def groq_chat(prompt: str, model: Optional[str] = None, temperature: float = 0.2) -> str:
    model = model or GROQ_MODEL
    try:
        completion = _client().chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
        )
        return completion.choices[0].message.content or ""
    except Exception as exc:  # noqa: BLE001
        return f"Error contacting Groq: {exc}"


def answer_query_with_clauses(query: str, clauses: list) -> str:
    joined = "\n\n".join(
        f"Clause {i + 1} (source: {c.get('source', 'unknown')}):\n{c.get('text', '')}"
        for i, c in enumerate(clauses[:5])
    )

    prompt = f"""You are a knowledgeable insurance policy assistant. Use ONLY the policy clauses below to answer the user's question.

Rules:
- If the treatment/condition is clearly covered, answer "Yes, covered" and explain why.
- If it falls under a waiting period that has not completed (e.g. a 2-year waiting period for surgeries or pre-existing conditions), answer "Not covered" and explain.
- If coverage is not mentioned or is ambiguous, answer "Not covered" and explain.
- Always end with a one-sentence reason.

POLICY CLAUSES:
{joined}

QUESTION:
{query}

Answer:"""

    return groq_chat(prompt)


def parse_query(user_query: str) -> str:
    prompt = PARSE_PROMPT.replace("{query}", user_query)
    return groq_chat(prompt)


def generate_decision(parsed_query: str, retrieved_chunks: list) -> str:
    context = "\n".join(c.get("text", "") for c in retrieved_chunks)
    prompt = DECISION_PROMPT.replace("{context}", context).replace("{query}", parsed_query)
    return groq_chat(prompt)

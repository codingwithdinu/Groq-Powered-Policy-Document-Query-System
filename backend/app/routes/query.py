from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services import retriever, llm_reasoner

router = APIRouter()


class QueryRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=2000)


@router.post("/query")
def handle_query(request: QueryRequest):
    query_text = request.query.strip()
    if not query_text:
        raise HTTPException(status_code=400, detail="Query cannot be empty.")

    # Retrieve relevant clauses using the ORIGINAL natural-language query
    # (not the parsed JSON) so the embedding is meaningful.
    matches = retriever.retrieve_chunks(query_text)

    if not matches:
        return {
            "query": query_text,
            "answer": (
                "No policy documents have been indexed yet. "
                "Please upload a policy document (PDF/DOCX/TXT) first."
            ),
            "clauses": [],
        }

    answer = llm_reasoner.answer_query_with_clauses(query_text, matches)
    return {"query": query_text, "answer": answer, "clauses": matches}

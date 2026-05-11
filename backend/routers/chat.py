from fastapi import APIRouter
from pydantic import BaseModel
from services.chat_service import answer_question

router = APIRouter()

class QueryRequest(BaseModel):
    question: str
    session_id: str | None = None

@router.post("/query")
async def query(req: QueryRequest):
    answer = await answer_question(req.question)
    return {"answer": answer}
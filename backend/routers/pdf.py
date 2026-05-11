from fastapi import APIRouter, UploadFile, File
from services.pdf_service import extract_text, chunk_text
from services.embedding_service import build_vectorstore

router = APIRouter()

@router.post("/upload")
async def upload_pdf(files: list[UploadFile] = File(...)):
    text = await extract_text(files)
    chunks = chunk_text(text)
    build_vectorstore(chunks)
    return {"status": "ok", "chunks": len(chunks)}
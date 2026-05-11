from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import pdf, chat

app = FastAPI(title="Talk2PDF API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pdf.router, prefix="/pdf", tags=["pdf"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])
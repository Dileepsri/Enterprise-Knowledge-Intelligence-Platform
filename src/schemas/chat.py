from typing import List

from pydantic import BaseModel


class Source(BaseModel):
    source: str
    chunk: int


class ChatRequest(BaseModel):
    session_id: str
    question: str


class ChatResponse(BaseModel):
    answer: str
    sources: List[Source]
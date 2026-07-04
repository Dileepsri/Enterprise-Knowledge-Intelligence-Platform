from typing import TypedDict, List


class AgentState(TypedDict):
    session_id: str
    question: str
    rewritten_question: str
    history: str
    documents: List
    context: str
    prompt: str
    answer: str
    sources: List
    retry_count: int
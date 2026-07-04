from typing import List


class PromptBuilder:
    """
    Builds prompts for the LLM.

    Responsibilities:
    - Keep prompts clean
    - Keep context organized
    - Limit prompt size
    """

    MAX_HISTORY_CHARS = 2000
    MAX_CONTEXT_CHARS = 6000

    def build(
        self,
        history: str,
        context: str,
        question: str,
    ) -> str:

        history = history[-self.MAX_HISTORY_CHARS:]
        context = context[:self.MAX_CONTEXT_CHARS]

        return f"""
You are an Enterprise AI Knowledge Assistant.

Answer ONLY using the retrieved context.

Rules:

1. Never invent information.
2. If information exists across multiple chunks,
   combine them.
3. You MAY:
   - summarize
   - compare
   - rank
   - recommend
   - explain
4. If the answer truly does not exist,
   reply exactly:

I couldn't find the answer in the uploaded documents.

==============================
Conversation History
==============================

{history}

==============================
Retrieved Context
==============================

{context}

==============================
User Question
==============================

{question}

Provide a detailed, well-structured answer.
"""
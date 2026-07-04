import re


class QuestionRewriter:
    """
    Rule-based conversational question rewriter.

    This class rewrites follow-up questions into
    standalone questions without making another
    Gemini API call.
    """

    def __init__(self):
        pass

    def rewrite(
        self,
        history: str,
        question: str,
    ) -> str:

        question = question.strip()

        # No history -> nothing to rewrite
        if not history.strip():
            return question

        lower = question.lower()

        follow_up_patterns = [
            "it",
            "that",
            "this",
            "that project",
            "this project",
            "the first one",
            "the second one",
            "the third one",
            "tell me more",
            "explain more",
            "explain it",
            "expand",
            "continue",
            "its",
            "their",
            "those",
            "these",
        ]

        if not any(
            pattern in lower
            for pattern in follow_up_patterns
        ):
            return question

        assistant_messages = re.findall(
            r"Assistant:(.*?)(?=\nUser:|$)",
            history,
            flags=re.DOTALL,
        )

        if not assistant_messages:
            return question

        previous_answer = assistant_messages[-1].strip()

        standalone_question = f"""
Previous Assistant Response:

{previous_answer}

Current User Question:

{question}

Answer the current question using the previous assistant response as conversational context.
"""

        return standalone_question.strip()
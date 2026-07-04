from collections import defaultdict


class MemoryManager:
    """
    Stores conversation history for each session.
    """

    def __init__(self):

        self.sessions = defaultdict(list)

    def add_message(
        self,
        session_id: str,
        role: str,
        content: str,
    ) -> None:

        self.sessions[session_id].append(
            {
                "role": role,
                "content": content,
            }
        )

    def get_history(
        self,
        session_id: str,
    ) -> str:

        history = self.sessions.get(session_id, [])

        if not history:
            return ""

        conversation = []

        for message in history:

            role = message["role"].capitalize()

            conversation.append(
                f"{role}: {message['content']}"
            )

        return "\n".join(conversation)

    def clear(
        self,
        session_id: str,
    ) -> None:

        if session_id in self.sessions:
            del self.sessions[session_id]

    def get_messages(
        self,
        session_id: str,
    ):

        return self.sessions.get(session_id, [])


memory = MemoryManager()
from collections import deque


class SessionMemory:

    def __init__(self, max_messages: int = 20):

        self.max_messages = max_messages

        self.sessions = {}

    def add_message(
        self,
        session_id: str,
        role: str,
        content: str
    ):

        if session_id not in self.sessions:

            self.sessions[session_id] = deque(
                maxlen=self.max_messages
            )

        self.sessions[session_id].append(
            {
                "role": role,
                "content": content
            }
        )

    def get_history(
        self,
        session_id: str
    ) -> str:

        if session_id not in self.sessions:

            return ""

        history = ""

        for message in self.sessions[session_id]:

            history += (
                f"{message['role'].capitalize()}: "
                f"{message['content']}\n"
            )

        return history

    def clear(
        self,
        session_id: str
    ):

        if session_id in self.sessions:

            del self.sessions[session_id]
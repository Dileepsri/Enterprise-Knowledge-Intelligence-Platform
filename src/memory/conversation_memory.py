from collections import deque


class ConversationMemory:
    """
    Stores recent conversation history.
    """

    def __init__(self, max_messages: int = 10):
        self.messages = deque(maxlen=max_messages)

    def add_user_message(self, message: str):
        self.messages.append(
            {
                "role": "user",
                "content": message
            }
        )

    def add_assistant_message(self, message: str):
        self.messages.append(
            {
                "role": "assistant",
                "content": message
            }
        )

    def get_history(self) -> str:

        if not self.messages:
            return ""

        history = ""

        for message in self.messages:

            history += (
                f"{message['role'].capitalize()}: "
                f"{message['content']}\n"
            )

        return history

    def clear(self):
        self.messages.clear()
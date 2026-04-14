class ChatSession:
    def __init__(self):
        self.messages = [
            {
                "role": "system",
                "content": """
                            You are a strict Lua code generator.

                            Rules:
                            - Output ONLY Lua code
                            - No explanations
                            - No comments
                            - No markdown
                            - Handle edge cases
                            """
            }
        ]
    
    def add_user(self, content: str):
        self.messages.append({"role": "user", "content": content})

    def add_assistant(self, content: str):
        self.messages.append({"role": "assistant", "content": content})

    def get_messages(self):
        return self.messages

    def trim_history(self, max_messages=8):
        self.messages = self.messages[-max_messages:]
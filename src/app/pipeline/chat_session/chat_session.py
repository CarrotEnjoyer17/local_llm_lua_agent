class ChatSession:
    def __init__(self, prompt_generate: str = ""):
        self.messages = [
            {
                "role": "system",
                "content": prompt_generate
            }
        ]
    
    def set_system(self, prompt_generate: str):
        self.messages[0] = {
                "role": "system",
                "content": prompt_generate
            }

    def add_user(self, content: str):
        self.messages.append({"role": "user", "content": content})

    def add_assistant(self, content: str):
        self.messages.append({"role": "assistant", "content": content})

    def get_messages(self):
        return self.messages

    def trim_history(self, max_messages=8):
        self.messages = self.messages[-max_messages:]
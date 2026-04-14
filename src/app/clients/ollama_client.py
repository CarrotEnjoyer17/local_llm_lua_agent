import requests
from .base_client import Client

class OllamaClient(Client):
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.session = requests.Session()
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, url_gen: str = "http://localhost:11434/api/generate",
                 url_chat: str = "http://localhost:11434/api/chat",
                 model: str = "qwen2.5-coder:7b-instruct-q4_K_M"):
        if self._initialized:
            return
        self.url_gen = url_gen
        self.url_chat = url_chat
        self.model = model
        self._initialized = True

    def _change_model(self, model_name: str) -> None:
        if model_name == "Qwen":
            self.model = "qwen2.5-coder:7b-instruct-q4_K_M"
        else:
            self.model = "deepseek-coder:6.7b-instruct-q4_K_M"

    def generate(self, prompt: str) -> str:
        self.session.trust_env = False
        response = self.session.post(
            self.url_gen,
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )
        return response.json()["response"]
    
    def chat(self, messages: list[dict]) -> str:
        self.session.trust_env = False
        response = self.session.post(
            self.url_chat,
            json={
                "model": self.model,
                "messages": messages,
                "stream": False
            },
            timeout=120
        )
        data = response.json()
        print(data)
        return data["message"]["content"]
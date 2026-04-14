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

    def __init__(self, url: str = "http://localhost:11434/api/generate",
                 model: str = "qwen2.5-coder:7b-instruct-q4_K_M"):
        if self._initialized:
            return
        self.url = url
        self.model = model
        self._initialized = True

    def _change_model(self, model_name: str) -> None:
        if model_name == "Qwen":
            self.model = "qwen2.5-coder:7b-instruct-q4_K_M"
        else:
            self.model = "deepseek-coder:6.7b-instruct-q4_K_M"

    def generate(self, prompt: str) -> str:
        print(prompt)
        self.session.trust_env = False
        response = self.session.post(
            self.url,
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )
        return response.json()["response"]
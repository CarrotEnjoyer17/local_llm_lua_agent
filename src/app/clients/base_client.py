from abc import ABC, abstractmethod
import requests

class Client(ABC):
    _instance = None

    @abstractmethod
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.session = requests.Session()
        return cls._instance

    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass
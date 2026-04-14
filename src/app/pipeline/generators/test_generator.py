from .base_generator import BaseGenerator
from app.clients.base_client import Client

class TestGenerator(BaseGenerator):
    def __init__(self, client: Client):
        self.client = client
    

    def _filter_tests(self, generated_tests: str) -> str:
        lines = generated_tests.split("\n")

        filtered = [
            line for line in lines
            if "function" not in line.lower()
        ]

        return "\n".join(filtered)


    def generate(self, task_prompt: str) -> str:
        return self.client.generate(task_prompt)
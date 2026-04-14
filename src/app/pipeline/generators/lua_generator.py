from .base_generator import BaseGenerator
from app.clients.base_client import Client
from app.pipeline.strategies.extraction import Extraction

class LuaGenerator(BaseGenerator):
    def __init__(self, client: Client):
        self.client = client
        self.prompt = """You are a senior Lua developer working in a secure offline environment.

                            Your task is to generate production-ready Lua code.

                            STRICT RULES:
                            - Output ONLY valid Lua code
                            - Do NOT include markdown (no ``` or language tags)
                            - Do NOT include explanations or comments
                            - Code must be syntactically correct
                            - Handle edge cases (e.g., invalid input, negative numbers)
                            - Optimize for performance and memory usage
                        """

    def generate(self, task: str) -> str:
        full_prompt = f"""
                        {self.prompt}
                    
                        Task:
                        {task}
                    """
        print(task)
        return self.client.generate(full_prompt)


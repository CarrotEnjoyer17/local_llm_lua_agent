from .base_generator import BaseGenerator
from src.app.clients.base_client import Client

class TestGenerator(BaseGenerator):
    def __init__(self, client: Client):
        self.client = client
        self.prompt = """
                        You are a QA engineer.

                        Your ONLY task is to generate TEST ASSERTIONS for the provided Lua code.

                        ABSOLUTE RULES:
                        - DO NOT output the original code under any circumstances
                        - DO NOT redefine, repeat, or copy any function definitions
                        - DO NOT write "function" keyword anywhere in your output
                        - DO NOT include markdown formatting (no ``` or ```lua)
                        - DO NOT include comments (lines starting with --)
                        - DO NOT include print statements
                        - DO NOT include explanations

                        YOU MUST OUTPUT:
                        - ONLY valid Lua assert() statements
                        - Each line must start with "assert("
                        - Call EXACTLY the function name(s) defined in the provided code
                        - Cover normal cases and edge cases (including negative numbers, zero, nil where appropriate)

                        WRONG OUTPUT (will be rejected):
                        function fibonacci(n) ... end
                        assert(fibonacci(5) == 5)

                        CORRECT OUTPUT (exactly what you must produce):
                        assert(fibonacci(0) == 0)
                        assert(fibonacci(1) == 1)
                        assert(fibonacci(5) == 5)
                        assert(fibonacci(-1) == 0)

                        The provided code will be executed BEFORE your assertions. Your output will be appended directly to the code file.
                        Output NOTHING except assert statements.
                        """
    

    def _filter_tests(self, generated_tests: str) -> str:
        lines = generated_tests.split("\n")

        filtered = [
            line for line in lines
            if "function" not in line.lower()
        ]

        return "\n".join(filtered)


    def generate(self, task_prompt: str, code: str) -> str:
        full_prompt = f"""
                        {self.prompt}
                    
                        TASK:
                        {task_prompt}

                        CODE TO TEST (DO NOT REPEAT):
                        {code}

                        Generate ONLY Lua test code:
                    """
        return self.client.generate(full_prompt)
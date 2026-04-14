class TestFastPrompt:
    def build(self, task: str, code: str) -> str:
        return f"""
                Write simple Lua tests using assert().

                RULES:
                - Output ONLY Lua code
                - No explanations
                - 3-5 test cases

                TASK:
                {task}

                CODE:
                {code}
                """
    

class TestStrictPrompt:
    def build(self, task: str, code: str) -> str:
        return f"""
                You are a QA engineer.

                Write robust Lua tests using assert().

                RULES:
                - Output ONLY Lua code
                - No explanations
                - Cover edge cases
                - Cover invalid input
                - Avoid duplicates

                TASK:
                {task}

                CODE:
                {code}

                Generate comprehensive test suite.
                """

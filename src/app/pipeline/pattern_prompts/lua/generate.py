class GenerateFastPrompt:
    def build(self, task: str = "") -> str:
        return f"""
                Write a Lua function.

                RULES:
                - Output ONLY Lua code
                - No explanations
                - No comments

                TASK:
                {task}
                """
    

class GenerateStrictPrompt:
    def build(self, task: str = "") -> str:
        return f"""
                You are a senior Lua developer.

                Generate production-ready Lua code.

                RULES:
                - Output ONLY valid Lua code
                - No explanations or comments
                - Handle edge cases (nil, invalid input, negative values)
                - Optimize performance

                TASK:
                {task}
                """
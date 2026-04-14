class ImproveFastPrompt:
    def build(self, code: str, errors) -> str:
        return f"""
                Fix Lua code.

                ERRORS:
                {errors}

                CODE:
                {code}

                RULES:
                - Output ONLY fixed Lua code
                - No explanations
                """


class ImproveStrictPrompt:
    def build(self, code: str, errors) -> str:
        return f"""
                You are a senior Lua developer.

                Fix the following Lua code.

                ERRORS:
                {errors}

                CODE:
                {code}

                REQUIREMENTS:
                - Fix all syntax errors
                - Fix runtime errors
                - Ensure correct logic
                - Handle edge cases
                - Optimize performance

                STRICT RULES:
                - Output ONLY Lua code
                - No comments
                - No explanations
                - No test code

                Return ONLY corrected code.
                """

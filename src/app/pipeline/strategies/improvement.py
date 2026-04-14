from app.clients.base_client import Client


class StrategyImprovement:
    def build_feedback(self, code, info):
        feedback = f"""
                    You are a senior Lua developer working in a secure offline environment.

                    The following code has issues:

                    ERRORS:
                    {info}

                    CODE:
                    {code}

                    TASK:
                    Fix the code so that:
                    - It passes syntax validation
                    - It produces correct output for the intended logic
                    - It handles edge cases (e.g., invalid input, negative numbers, nil values)
                    - It is optimized for performance and memory usage

                    STRICT OUTPUT RULES:
                    - Output ONLY the corrected Lua code
                    - Do NOT include any test code (no print statements, no assertions, no example calls)
                    - Do NOT include markdown formatting (no ```lua or ```)
                    - Do NOT include explanations, comments, or notes
                    - The output must be a pure, production-ready function

                    Return ONLY the corrected Lua function.
                    """

        return feedback


class Improvement:
    def __init__(self, strategy):
        self.strategy = strategy

    def build_feedback(self, code, error):
        return self.strategy.build_feedback(code, error)
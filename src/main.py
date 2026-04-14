from app.bootstrap import setup_lua
from app.services.code_generation import CodeGenerationService

class CodeGenerator:
    def __init__(self):
        setup_lua()
        self.service = CodeGenerationService(language="lua")
    def get_predict(self, prompt: str) -> str:
        result = self.service.process(prompt)
        res = (
            "=== RESULT ===\n"
            +
            f"Success: {result['success']}\n"
            +
            f"Final code:\n{result['final_code']}\n"
            +
            f"Validation: {result['validation']}\n"
            +
            f"Improvement_attempts: {result["improvement_attempts"]}\n"
            +
            f"Log: {result["iterations"]}\n"
            +
            f"Message: {self.service.user_chat.get_messages()}"
        )
        return res
        # print("=== RESULT ===")
        # print(f"Success: {result['success']}")
        # print(f"Final code:\n{result['final_code']}")
        # print(f"Validation: {result['validation']}")
        # print(f"Improvement_attempts: {result["improvement_attempts"]}")
        # print(f"Log: {result["iterations"]}")

app = CodeGenerator()
print(app.get_predict("Please<. .> write me a buble sort"))
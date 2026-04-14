from app.bootstrap import setup_lua
from app.services.code_generation import CodeGenerationService

class CodeGenerator:
    def __init__(self):
        setup_lua()
        self.service = CodeGenerationService(language="lua")
    def get_predict(self, prompt: list[dict]) -> dict:
        result = self.service.process(prompt)
        result['message'] = self.service.user_chat.get_messages()
        return result
        # print("=== RESULT ===")
        # print(f"Success: {result['success']}")
        # print(f"Final code:\n{result['final_code']}")
        # print(f"Validation: {result['validation']}")
        # print(f"Improvement_attempts: {result["improvement_attempts"]}")
        # print(f"Log: {result["iterations"]}")

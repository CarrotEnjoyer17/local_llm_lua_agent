from src.app.bootstrap import setup_lua
from src.app.services.code_generation import CodeGenerationService

setup_lua()

service = CodeGenerationService(language="lua")
result = service.process("Write a Lua function to compute fibonachi")

print("=== RESULT ===")
print(f"Success: {result['success']}")
print(f"Final code:\n{result['final_code']}")
print(f"Validation: {result['validation']}")
print(f"Test Code:\n{result['test_code']}")
print(f"Improvement_attempts: {result["improvement_attempts"]}")
print(f"Log: {result["iterations"]}")
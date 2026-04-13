from services.code_generation import CodeGenerationService

service = CodeGenerationService(language="lua")
result = service.process("Write a Lua function to compute factorial")

print("=== RESULT ===")
print(f"Success: {result['success']}")
print(f"Clean code:\n{result['clean_code']}")
print(f"Validation: {result['validation']}")
print(f"Execution output: {result['execution']['stdout']}")
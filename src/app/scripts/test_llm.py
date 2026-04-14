# import requests
# import re

# from core.save_code import save_code

# OLLAMA_URL = "http://localhost:11434/api/generate"
# MODEL = "qwen2.5-coder:7b-instruct-q4_K_M"


# import subprocess


# def validate_lua(filename):
#     result = subprocess.run(
#         ["luac", "-p", filename],
#         capture_output=True,
#         text=True
#     )

#     if result.returncode != 0:
#         return False, result.stderr

#     return True, "OK"

# def extract_lua_code(text):
#     match = re.search(r"```lua\s*(.*?)\s*```", text, re.DOTALL)
#     if match:
#         return match.group(1).strip()

#     match = re.search(r"```\s*(.*?)\s*```", text, re.DOTALL)
#     if match:
#         return match.group(1).strip()

#     return text.strip()

# def generate(prompt: str) -> str:
#     response = requests.post(
#         OLLAMA_URL,
#         json={
#             "model": MODEL,
#             "prompt": prompt,
#             "stream": False
#         }
#     )

#     data = response.json()
#     return data["response"]


# def run_lua(filename):
#     result = subprocess.run(
#         ["lua", filename],
#         capture_output=True,
#         text=True
#     )

#     return result.stdout, result.stderr

# def add_test(code):
#     return code + "\n\nprint(factorial(5))"


# def improve_code(code, error):
#     prompt = f"""
#             The following Lua {code} has an error:
            
#             {error}
            
#             Fix the code. Output only corrected Lua code.
#             """

#     return generate(prompt)


# if __name__ == "__main__":
#     prompt = "You are a senior Lua developer working in a secure offline environment.\n\nYour task is to generate production-ready Lua code.\n\nSTRICT RULES:\n- Output ONLY valid Lua code\n- Do NOT include markdown (no ``` or language tags)\n- Do NOT include explanations or comments\n- Code must be syntactically correct\n- Handle edge cases (e.g., invalid input, negative numbers)\n- Optimize for performance and memory usage\n\nWrite a Lua function to compute factorial"

#     code = generate(prompt)

#     print("=== RESULT ===")
#     print(code)

#     lua_code = extract_lua_code(code)
#     lua_code = add_test(lua_code)
#     print("=== LUA CODE ===")
#     print(lua_code)

#     print("=== SAVE CODE ===")
#     save_code(lua_code, "data/test1.lua")

#     print("=== VALIDATE ===")
#     valid, error = validate_lua("data/test1.lua")

#     print("Valid:", valid)
#     print("Error:", error)

#     if not valid:
#         print("Fixing code...")

#         new_code = improve_code(code, error)

#         save_code(new_code)

#     stdout, stderr = run_lua("data/test1.lua")

#     print("Output:", stdout)
#     print("Error:", stderr)





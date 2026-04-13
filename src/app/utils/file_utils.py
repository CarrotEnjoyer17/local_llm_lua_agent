import subprocess

def save_code(code, filename="generated.lua"):
    with open(filename, "w") as f:
        f.write(code)


def run_lua(filename):
    result = subprocess.run(
        ["lua", filename],
        capture_output=True,
        text=True
    )

    return result.stdout, result.stderr
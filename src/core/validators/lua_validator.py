from .base_validators import BaseValidator
import subprocess
import tempfile
import os


class LuaValidator(BaseValidator):
    def validate(self, code: str) -> tuple[bool, str]:
        with tempfile.NamedTemporaryFile(
                mode='w',
                suffix='.lua',
                delete=False,
                encoding='utf-8'
        ) as f:
            f.write(code)
            temp_filename = f.name

        try:
            result = subprocess.run(
                ["luac", "-p", temp_filename],
                capture_output=True,
                text=True
            )

            if result.returncode != 0:
                return False, result.stderr.strip()

            return True, "OK"

        finally:
            os.unlink(temp_filename)
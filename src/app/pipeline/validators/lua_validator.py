from .base_validators import BaseValidator
import subprocess
import tempfile
import os

from dataclasses import dataclass
from abc import ABC, abstractmethod


@dataclass(slots=True)
class LuaError:
    type: str
    error: str

    def __str__(self) -> str:
        type_name = {
            "syntax": "Syntax Error",
            "runtime": "Runtime Error",
            "execute": "Execution Error",
            "timeout": "Timeout Error",
        }.get(self.type, self.type.capitalize())

        return f"{type_name}: {self.error}"


class BaseStrategyLua(ABC):
    @abstractmethod
    def check(self, filename: str) -> LuaError:
        pass


class StrategyLuaSyntax(BaseStrategyLua):
    def check(self, filename: str) -> LuaError:
        syntax = subprocess.run(
            ["luac", "-p", filename],
            capture_output=True,
            text=True,
        )

        if syntax.returncode != 0:
            return LuaError("syntax", syntax.stderr.strip() or "syntax error")

        return LuaError("syntax", "ok")


class StrategyLuaExecute(BaseStrategyLua):
    def check(self, filename: str) -> LuaError:
        execution = subprocess.run(
            ["lua", filename],
            capture_output=True,
            text=True,
            timeout=2,
        )

        if execution.returncode != 0:
            message = execution.stderr.strip() or execution.stdout.strip() or "runtime error"
            return LuaError("runtime", message)

        return LuaError("execute", "ok")


class LuaValidator(BaseValidator):
    def __init__(self, strategy_syntax: BaseStrategyLua, strategy_execute: BaseStrategyLua):
        self.syntax = strategy_syntax
        self.execute = strategy_execute

    def validate(self, code: str) -> list[LuaError]:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".lua",
            delete=False,
            encoding="utf-8",
        ) as f:
            f.write(code)
            temp_filename = f.name

        try:
            syntax_result = self.syntax.check(temp_filename)
            if syntax_result.error.lower() != "ok":
                return [syntax_result]

            execute_result = self.execute.check(temp_filename)
            return [syntax_result, execute_result]

        except subprocess.TimeoutExpired:
            return [LuaError("timeout", "Execution timeout (possible infinite loop)")]

        finally:
            os.unlink(temp_filename)
from abc import ABC, abstractmethod
from typing import Optional
import re


class TestingStrategy(ABC):

    @abstractmethod
    def apply(self, code: str) -> str:
        pass


class AddPrintStatement(TestingStrategy):

    def __init__(self, test_value: int = 5):
        self.test_value = test_value

    def _extract_function_name(self, code: str) -> str:
        match = re.search(r"function\s+(\w+)\s*\(", code)
        if match:
            return match.group(1)
        return "main"

    def apply(self, code: str) -> str:
        func_name = self._extract_function_name(code)
        return f"{code}\n\nprint({func_name}({self.test_value}))"


class AddAssertions(TestingStrategy):

    def __init__(self, test_cases: Optional[list[tuple]] = None):
        self.test_cases = test_cases

    def _extract_function_name(self, code: str) -> str:
        match = re.search(r"function\s+(\w+)\s*\(", code)
        if match:
            return match.group(1)
        return "main"

    def _generate_test_cases(self, func_name: str) -> list[tuple]:
        if self.test_cases:
            return self.test_cases

        if "factorial" in func_name.lower():
            return [(0, 1), (1, 1), (5, 120), (6, 720)]
        elif "fibonacci" in func_name.lower() or "fib" in func_name.lower():
            return [(0, 0), (1, 1), (2, 1), (3, 2), (4, 3), (5, 5), (6, 8), (10, 55)]
        elif "sum" in func_name.lower():
            return [([1, 2, 3], 6), ([], 0), ([5], 5), ([1, -1, 2], 2)]
        elif "reverse" in func_name.lower():
            return [("hello", "olleh"), ("", ""), ("a", "a"), ("123", "321")]
        elif "max" in func_name.lower():
            return [([1, 5, 3], 5), ([10], 10), ([-1, -5, -3], -1)]
        elif "min" in func_name.lower():
            return [([1, 5, 3], 1), ([10], 10), ([-1, -5, -3], -5)]
        elif "is_even" in func_name.lower() or "even" in func_name.lower():
            return [(2, True), (3, False), (0, True), (-4, True), (-3, False)]
        elif "is_prime" in func_name.lower() or "prime" in func_name.lower():
            return [(2, True), (3, True), (4, False), (5, True), (1, False), (0, False)]
        else:
            return [(5, "?"), (0, "?"), (10, "?")]

    def _format_value(self, value) -> str:
        if isinstance(value, str):
            return f'"{value}"'
        elif isinstance(value, list):
            return "{" + ", ".join(self._format_value(v) for v in value) + "}"
        elif value is True:
            return "true"
        elif value is False:
            return "false"
        elif value == "?":
            return '"?"'
        return str(value)

    def apply(self, code: str) -> str:
        func_name = self._extract_function_name(code)
        test_cases = self._generate_test_cases(func_name)

        assertions = []
        for args, expected in test_cases:
            args_str = self._format_value(args) if isinstance(args, (list, tuple)) else self._format_value(args)
            expected_str = self._format_value(expected)

            if expected == "?":
                assertions.append(f'print(string.format("{func_name}(%s) = %s", {args_str}, {func_name}({args_str})))')
            else:
                assertions.append(f"assert({func_name}({args_str}) == {expected_str})")

        test_block = "\n".join(assertions)
        if any(expected != "?" for _, expected in test_cases):
            test_block += "\nprint('All tests passed!')"

        return f"{code}\n\n{test_block}"


class AddLoopTest(TestingStrategy):

    def __init__(self, start: int = 0, end: int = 10):
        self.start = start
        self.end = end

    def _extract_function_name(self, code: str) -> str:
        match = re.search(r"function\s+(\w+)\s*\(", code)
        if match:
            return match.group(1)
        return "main"

    def apply(self, code: str) -> str:
        func_name = self._extract_function_name(code)
        loop_code = f"""
                        for i = {self.start}, {self.end} do
                            print(string.format("{func_name}(%d) = %s", i, tostring({func_name}(i))))
                        end"""
        return f"{code}\n{loop_code}"


class NoTest(TestingStrategy):

    def apply(self, code: str) -> str:
        return code


class InteractiveTest(TestingStrategy):

    def _extract_function_name(self, code: str) -> str:
        match = re.search(r"function\s+(\w+)\s*\(", code)
        if match:
            return match.group(1)
        return "main"

    def apply(self, code: str) -> str:
        func_name = self._extract_function_name(code)
        interactive = f"""
                        print("Enter input for {func_name}:")
                        local input_str = io.read()
                        local n = tonumber(input_str) or input_str
                        print(string.format("{func_name}(%s) = %s", tostring(n), tostring({func_name}(n))))"""
        return f"{code}\n{interactive}"
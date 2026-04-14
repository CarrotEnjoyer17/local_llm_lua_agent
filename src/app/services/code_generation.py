from app.pipeline.factories.validator_factory import ValidatorFactory
from app.clients.ollama_client import OllamaClient

from app.pipeline.strategies.extraction import StrategyExtraction, Extraction
from app.pipeline.validators.lua_validator import StrategyLuaSyntax, StrategyLuaExecute
from app.pipeline.strategies.testing import AddAssertions
from app.pipeline.generators.test_generator import TestGenerator
from app.pipeline.strategies.prompts_manager import PromptsManager
from app.pipeline.chat_session.chat_session import ChatSession
from app.utils.file_utils import save_code


class CodeGenerationService:
    def __init__(self, language: str, mode: str = "fast"):
        self.language = language
        self.client = OllamaClient()

        self.extraction = Extraction(StrategyExtraction())

        self.testing = AddAssertions()
        self.test_generator = TestGenerator(self.client)

        self.validator = ValidatorFactory.create(
            language,
            strategy_syntax=StrategyLuaSyntax(),
            strategy_execute=StrategyLuaExecute(),
        )

        self.prompt_manager = PromptsManager(mode)
        self.user_chat = ChatSession(self.prompt_manager.build("generate"))

    def _format_errors(self, info) -> str:
        errors = [str(err) for err in info if err.error.lower() != "ok"]
        return "\n".join(errors) if errors else "No errors"
    

    def process(self, task: str) -> dict:
        result = {
            "success": False,
            "test_code": "",
            "validation": {"valid": False, "info": []},
            "improvement_attempts": 0,
            "final_code": "",
            "iterations": [],
        }

        self.user_chat.add_user(task)

        code = self.client.chat(self.user_chat.get_messages())
        code = self.extraction.extract(code)

        self.user_chat.add_assistant(code)

        test_prompt = self.prompt_manager.build("test", task=task, code=code)

        generated_tests = self.test_generator.generate(test_prompt)
        generated_tests = self.test_generator._filter_tests(generated_tests)

        if not generated_tests or "assert" not in generated_tests.lower():
            generated_tests = self.testing.apply(code)

        result["test_code"] = generated_tests


        max_attempts = 3

        for attempt in range(max_attempts):

            # ⚠️ validate ONLY code (не тесты!)
            info = self.validator.validate(code)

            valid = all(err.error.lower() == "ok" for err in info)

            result["validation"]["info"] = info
            result["validation"]["valid"] = valid

            result["iterations"].append({
                "attempt": attempt,
                "info": info
            })

            if valid:
                break


            feedback = self.prompt_manager.build(
                "improve",
                code=code,
                errors=self._format_errors(info),
            )

            improved = self.client.generate(feedback)
            improved = self.extraction.extract(improved)

            # защита от мусора
            if improved and len(improved) > 10:
                code = improved
                self.user_chat.add_assistant(code)


        result["improvement_attempts"] = attempt
        result["final_code"] = code

        save_code(code)

        result["success"] = result["validation"]["valid"]

        return result
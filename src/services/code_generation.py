from core.factories.generator_factory import GeneratorFactory
from core.generators.lua_generator import LuaGenerator

from core.factories.validator_factory import ValidatorFactory
from core.validators.lua_validator import  LuaValidator

from clients.ollama_client import OllamaClient

from core.strategies.extraction import StrategyExtraction, Extraction
from core.strategies.improvement import StrategyImprovement, Improvement
from core.strategies.testing import AddPrintStatement

from utils.file_utils import save_code, run_lua

GeneratorFactory.register("lua", LuaGenerator)
ValidatorFactory.register("lua", LuaValidator)



class CodeGenerationService:
    def __init__(self, language: str):
        self.language = language

        self.client = OllamaClient()

        self.strategy_extract = StrategyExtraction()
        self.extraction = Extraction(self.strategy_extract)

        self.strategy_improvement = StrategyImprovement()
        self.improvement = Improvement(self.client, self.strategy_improvement)

        self.testing = AddPrintStatement()

        self.generator = GeneratorFactory.create(
            language,
            client=self.client,
        )
        self.validator = ValidatorFactory.create(language)

    def process(self, task_prompt: str) -> dict:
        result = {
            "success": False,
            "raw_response": "",
            "clean_code": "",
            "test_code": "",
            "validation": {"valid": False, "error": None},
            "improvement_attempts": 0,
            "execution": {"stdout": "", "stderr": "", "success": False},
            "final_code": ""
        }

        raw = self.generator.generate(task_prompt)
        result["raw_response"] = raw

        clean = self.extraction.extract(raw)
        result["clean_code"] = clean

        test_code = self.testing.apply(clean)
        result["test_code"] = test_code
        current_code = test_code

        max_attempts = 3
        for attempt in range(max_attempts):
            valid, error = self.validator.validate(current_code)
            result["validation"] = {"valid": valid, "error": error}

            if valid:
                break

            result["improvement_attempts"] += 1
            improved = self.improvement.improve(current_code, error)
            current_code = self.testing.apply(improved)

        save_code(current_code)

        stdout, stderr = run_lua("generated.lua")

        result["execution"] = {
            "stdout": stdout,
            "stderr": stderr,
            "success": stderr == ""
        }

        result["final_code"] = current_code

        result["success"] = (
                result["validation"]["valid"]
                and result["execution"]["success"]
        )

        return result



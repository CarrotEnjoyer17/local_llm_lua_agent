from src.app.pipeline.factories.generator_factory import GeneratorFactory

from src.app.pipeline.factories.validator_factory import ValidatorFactory

from src.app.clients.ollama_client import OllamaClient

from src.app.pipeline.strategies.extraction import StrategyExtraction, Extraction
from src.app.pipeline.strategies.improvement import StrategyImprovement, Improvement
from src.app.pipeline.validators.lua_validator import StrategyLuaSyntax, StrategyLuaExecute
from src.app.pipeline.strategies.testing import AddAssertions

from src.app.utils.file_utils import save_code, run_lua




class CodeGenerationService:
    def __init__(self, language: str):
        self.language = language

        self.client = OllamaClient()

        self.strategy_extract = StrategyExtraction()
        self.extraction = Extraction(self.strategy_extract)

        self.strategy_improvement = StrategyImprovement()
        self.improvement = Improvement(self.client, self.strategy_improvement)

        self.testing = AddAssertions()

        self.generator = GeneratorFactory.create(
            language,
            client=self.client,
        )

        
        self.validator = ValidatorFactory.create(language,
                                                 strategy_syntax=StrategyLuaSyntax(),
                                                 strategy_execute=StrategyLuaExecute())

    def process(self, task_prompt: str) -> dict:
        result = {
            "success": False,
            "raw_response": "",
            "test_code": "",
            "validation": {"valid": False, "info": []},
            "improvement_attempts": 0,
            "final_code": "",
            "iterations": []
        }

        raw = self.generator.generate(task_prompt)
        result["raw_response"] = raw


        code = raw

        max_attempts = 3
        for attempt in range(max_attempts):
            test_code = self.testing.apply(code)
            test_code = self.extraction.extract(test_code)

            info = self.validator.validate(test_code)
            result["validation"]["info"] = info

            result["validation"]["valid"] = all(
                                                err.type in ["syntax", "execute"] and err.error.lower() == "ok"
                                                for err in info
                                            )

            result["iterations"].append({
                "attempt":attempt,
                "info": info
            }) 

            if result["validation"]["valid"]:
                break

            code = self.improvement.improve(code, info)

        result["improvement_attempts"] = attempt

        result["test_code"] = test_code
        result["final_code"] = self.extraction.extract(code)
        save_code(result["final_code"])

        result["success"] = result["validation"]["valid"]


        return result



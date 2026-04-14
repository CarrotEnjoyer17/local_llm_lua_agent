from app.pipeline.pattern_prompts.lua.generate import GenerateFastPrompt, GenerateStrictPrompt
from app.pipeline.pattern_prompts.lua.improve import ImproveFastPrompt, ImproveStrictPrompt
from app.pipeline.pattern_prompts.lua.test import TestFastPrompt, TestStrictPrompt


class StrategyFastLua:
    def __init__(self):
        self.generate_prompt_builder = GenerateFastPrompt()
        self.improve_prompt_builder = ImproveFastPrompt()
        self.test_prompt_builder = TestFastPrompt()
    
    def build_generate_prompt(self, task: str) -> str:
        return self.generate_prompt_builder.build(task)
    
    def build_improve_prompt(self, code: str, errors: str) -> str:
        return self.improve_prompt_builder.build(code, errors)
    
    def build_test_prompt(self, task: str, code: str) -> str:
        return self.test_prompt_builder.build(task, code)
    

class StrategyStrictLua:
    def __init__(self):
        self.generate_prompt_builder = GenerateStrictPrompt()
        self.improve_prompt_builder = ImproveStrictPrompt()
        self.test_prompt_builder = TestStrictPrompt()
    
    def build_generate_prompt(self, task: str) -> str:
        return self.generate_prompt_builder.build(task)
    
    def build_improve_prompt(self, code: str, errors: str) -> str:
        return self.improve_prompt_builder.build(code, errors)
    
    def build_test_prompt(self, task: str, code: str) -> str:
        return self.test_prompt_builder.build(task, code)


class PromptsManager:
    def __init__(self, mode: str = "fast"):
        self.mode = mode
        self._set_strategy(mode)
    

    def _set_strategy(self, mode: str):
        self.mode = mode

        if self.mode == "fast":
            self.strategy_build = StrategyFastLua()
        elif self.mode == "strict":
            self.strategy_build = StrategyStrictLua()
        else:
            raise ValueError(f"Unknown mode: {self.mode}. Use 'fast' or 'strict'.")
    

    def set_mode(self, mode: str):
        self.mode = mode
        self._set_strategy(mode)


    def build(self, stage: str, **kwargs):
        if stage.lower() == "generate":
            return self.strategy_build.build_generate_prompt(kwargs.get("task", ""))
        
        if stage.lower() == "improve":
            return self.strategy_build.build_improve_prompt(
                kwargs.get("code", ""),
                kwargs.get("errors", "")
            )
        
        if stage.lower() == "test":
            return self.strategy_build.build_test_prompt(
                kwargs.get("task", ""),
                kwargs.get("code", "")
            )



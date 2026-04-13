import re


class StrategyExtraction:
    def extract(self, text: str) -> str:
        lua_blocks = re.findall(r"```lua\s*(.*?)\s*```", text, re.DOTALL)
        if lua_blocks:
            return "\n\n".join(block.strip() for block in lua_blocks)

        all_blocks = re.findall(r"```\s*(.*?)\s*```", text, re.DOTALL)
        if all_blocks:
            return "\n\n".join(block.strip() for block in all_blocks)

        return text.strip()



class Extraction:
    def __init__(self, strategy=StrategyExtraction()):
        self.strategy = strategy

    def extract(self, text: str) -> str:
        return self.strategy.extract(text)


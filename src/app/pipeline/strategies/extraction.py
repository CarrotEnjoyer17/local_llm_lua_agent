import re


class StrategyExtraction:
    def extract(self, text: str) -> str:
        match = re.search(r"```lua\s*(.*?)\s*```", text, re.DOTALL)
        if match:
            return match.group(1).strip()

        match = re.search(r"```\s*(.*?)\s*```", text, re.DOTALL)
        if match:
            return match.group(1).strip()

        return text.strip()



class Extraction:
    def __init__(self, strategy=StrategyExtraction()):
        self.strategy = strategy

    def extract(self, text: str) -> str:
        return self.strategy.extract(text)


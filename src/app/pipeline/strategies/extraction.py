import re


import re


class StrategyExtraction:
    def extract(self, text: str) -> str:
        if not text:
            return ""

        text = text.strip()

        blocks = re.findall(
            r"```(?:lua)?\s*(.*?)\s*```",
            text,
            re.DOTALL | re.IGNORECASE
        )

        if blocks:
            text = "\n\n".join(blocks)

        text = re.sub(r"```", "", text)
        text = re.sub(r"`", "", text)

        text = re.sub(r"^\s*lua\s*$", "", text, flags=re.MULTILINE | re.IGNORECASE)

        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()



class Extraction:
    def __init__(self, strategy=StrategyExtraction()):
        self.strategy = strategy

    def extract(self, text: str) -> str:
        return self.strategy.extract(text)

